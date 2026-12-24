#!/usr/bin/env python3
"""Sync vendored skills from upstream. Stdlib only.

Unpatched skills are replaced by the upstream copy. Patched skills get a
three-way merge per file (base = recorded upstream commit, ours = local,
theirs = new upstream); conflicts keep their markers. Writes a Markdown
summary to --summary for the PR body, with risky additions listed for review.
Exit 0 always, unless setup fails or upstream has a symlink in a copied skill.
"""
import argparse
import difflib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Additions a reviewer must look at. A prompt to read, not a malware scanner.
RISKS = [
    ("link", re.compile(r"https?://", re.I)),
    ("command", re.compile(r"\b(curl|wget|npx|uvx|pipx|pip3? install|npm (i|install)|base64|eval|sudo|ssh|rm -\w*r)\b"
                           r"|\|\s*(ba|z)?sh\b|!`", re.I)),
    ("hidden character", re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff"
                                    "\U000e0000-\U000e007f]")),
]


def git(*args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, check=True,
                          capture_output=True, text=True).stdout.strip()


def files_under(base, rel):
    d = base / rel
    return {p.relative_to(d) for p in d.rglob("*") if p.is_file()} if d.is_dir() else set()


def refuse_symlinks(base, rel):
    """A symlink could copy a file from the machine that runs the sync into a public PR."""
    d = base / rel
    if d.resolve() != base.resolve() / rel or any(p.is_symlink() for p in d.rglob("*")):
        raise SystemExit(f"upstream has a symlink in or above {rel}; sync stopped, nothing to merge")


def risky_additions(name, old, new):
    """List what new adds over old. Never quote upstream text: it ends up in the PR body."""
    found = []
    if old is None and not name.endswith(".md"):
        found.append(f"- `{name}`: new file that is not Markdown")
    a = (old or b"").decode(errors="replace").splitlines()
    b = new.decode(errors="replace").splitlines()
    for tag, _, _, start, end in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag in ("insert", "replace"):
            for i in range(start, end):
                kinds = [k for k, rx in RISKS if rx.search(b[i])]
                if kinds:
                    found.append(f"- `{name}:{i + 1}`: {', '.join(kinds)}")
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="report only, change nothing")
    ap.add_argument("--summary", default=None, help="write the PR body here")
    ap.add_argument("--ref", default="HEAD", help="upstream ref to sync to")
    args = ap.parse_args()

    vendor_path = ROOT / "vendor.json"
    vendor = json.loads(vendor_path.read_text())
    repo, old = vendor["upstream"]["repo"], vendor["upstream"]["commit"]

    tmp = Path(tempfile.mkdtemp())
    up = tmp / "upstream"
    git("clone", "--quiet", "--filter=blob:none", repo, str(up))
    new = git("rev-parse", args.ref, cwd=up)
    lines = [f"Upstream `{repo}`: `{old[:7]}` to `{new[:7]}`.", ""]
    if new == old:
        print("up to date")
        return 0

    base = tmp / "base"
    git("worktree", "add", "--quiet", "--detach", str(base), old, cwd=up)
    git("checkout", "--quiet", new, cwd=up)

    empty = tmp / "empty"
    empty.touch()

    for s in vendor["skills"]:  # before any file is copied
        if (up / s["upstream_path"]).is_dir():
            refuse_symlinks(up, s["upstream_path"])

    conflicts, changed, notes, risky = [], [], [], []
    for s in vendor["skills"]:
        local, rel = ROOT / s["path"], s["upstream_path"]
        if not (up / rel).is_dir():
            notes.append(f"- `{rel}` no longer exists upstream; local copy left alone.")
            continue
        theirs, basef, ours = files_under(up, rel), files_under(base, rel), files_under(ROOT, s["path"])
        touched = False
        for f in sorted(theirs | basef):
            t, b, o = up / rel / f, base / rel / f, local / f
            if f in theirs and f in basef and t.read_bytes() == b.read_bytes():
                continue  # upstream did not change this file
            touched = True
            if f in theirs:
                risky += risky_additions(f"{rel}/{f}", b.read_bytes() if f in basef else None, t.read_bytes())
            merge = s["patched"] and f in ours and f in theirs
            if args.dry_run and not merge:
                continue
            if f not in theirs:  # removed upstream
                if f in ours and (not s["patched"] or o.read_bytes() == b.read_bytes()):
                    o.unlink()
                continue
            if not merge:
                o.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(t, o)
                continue
            if f not in basef:  # added on both sides: merge against an empty base
                b = empty
            r = subprocess.run(["git", "merge-file", *(["-p"] if args.dry_run else []),
                                "-L", "local", "-L", "base", "-L", "upstream",
                                str(o), str(b), str(t)], capture_output=True)
            if r.returncode > 0:
                conflicts.append(f"{s['path']}/{f}")
            elif r.returncode < 0:
                raise SystemExit(f"merge-file failed on {o}")
        if touched:
            changed.append(f"- `{s['path']}`" + (" (patched, merged)" if s["patched"] else ""))

    lines += ["## Changed skills", *(changed or ["- none"]), ""]
    if risky:
        lines += ["## Check by hand (upstream additions, line numbers in the upstream file)", *risky, ""]
    if conflicts:
        lines += ["## Conflicts (markers left in place, resolve before merging)",
                  *[f"- `{c}`" for c in conflicts], ""]
    if notes:
        lines += ["## Notes", *notes, ""]

    if not args.dry_run:
        text = vendor_path.read_text()
        vendor_path.write_text(re.sub(r'("commit":\s*")[0-9a-f]{40}"', rf'\g<1>{new}"', text, count=1))
        chk = subprocess.run([sys.executable, "scripts/check.py"], cwd=ROOT, capture_output=True, text=True)
        out = (chk.stdout + chk.stderr).strip().splitlines()[-15:]
        lines += ["## scripts/check.py", "```", *out, "```", ""]

    body = "\n".join(lines)
    print(body)
    if args.summary:
        Path(args.summary).write_text(body)
    shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
