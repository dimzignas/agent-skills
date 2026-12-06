#!/usr/bin/env python3
"""Static checks for the agent-skills plugin. Stdlib only. Exit 1 on any failure."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def fail(msg):
    errors.append(msg)


def rel(p):
    return str(p.relative_to(ROOT))


def frontmatter(path):
    m = re.match(r"---\n(.*?)\n---\n", path.read_text(), re.S)
    return m.group(1) if m else None


def field(fm, key):
    m = re.search(rf"^{key}:\s*(.+)$", fm, re.M)
    return m.group(1).strip().strip('"').strip("'") if m else None


plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
vendor = json.loads((ROOT / "vendor.json").read_text())
readme = (ROOT / "README.md").read_text()

listed = [p.removeprefix("./") for p in plugin["skills"]]
vendored = {s["path"] for s in vendor["skills"]}
on_disk = {rel(p.parent) for p in (ROOT / "skills").glob("*/*/SKILL.md")}

# plugin.json <-> disk
for p in listed:
    if not (ROOT / p / "SKILL.md").is_file():
        fail(f"plugin.json lists {p} but it has no SKILL.md")
for p in sorted(on_disk - set(listed)):
    fail(f"{p} exists but is not listed in plugin.json")

# CHANGELOG.md has an Unreleased section and an entry for the current version
changelog = ROOT / "CHANGELOG.md"
version = plugin.get("version", "")
if not changelog.is_file():
    fail("CHANGELOG.md is missing")
else:
    log_text = changelog.read_text()
    if "## [Unreleased]" not in log_text:
        fail("CHANGELOG.md has no '## [Unreleased]' section")
    if not re.search(rf"^## \[{re.escape(version)}\] - \d{{4}}-\d{{2}}-\d{{2}}$", log_text, re.M):
        fail(f"CHANGELOG.md has no '## [{version}] - YYYY-MM-DD' heading")

# vendor.json
for p in sorted(vendored):
    if p not in on_disk:
        fail(f"vendor.json lists {p} but it does not exist")

# SKILL.md frontmatter, README entry, docs page, invocation policy
for p in sorted(on_disk):
    skill = ROOT / p / "SKILL.md"
    fm = frontmatter(skill)
    if fm is None:
        fail(f"{p}/SKILL.md has no frontmatter")
        continue
    name = Path(p).name
    if field(fm, "name") != name:
        fail(f"{p}/SKILL.md name is {field(fm, 'name')!r}, folder is {name!r}")
    if not field(fm, "description"):
        fail(f"{p}/SKILL.md has no description")
    if f"({p}/SKILL.md)" not in readme:
        fail(f"README.md has no link to {p}/SKILL.md")
    row = next((l for l in readme.splitlines() if f"({p}/SKILL.md)" in l), "")
    if p in vendored and f"aihero.dev/skills-{name})" not in row:
        fail(f"README.md row for {p} has no aihero.dev docs link")
    if p not in vendored:
        if f"(docs/{Path(p).parent.name}/{name}.md)" not in row:
            fail(f"README.md row for {p} has no docs page link")
        bucket = Path(p).parent.name
        if not (ROOT / "docs" / bucket / f"{name}.md").is_file():
            fail(f"own skill {p} has no docs/{bucket}/{name}.md")
    user_invoked = field(fm, "disable-model-invocation") == "true"
    yaml = ROOT / p / "agents/openai.yaml"
    if yaml.is_file():
        implicit_off = re.search(r"allow_implicit_invocation:\s*false", yaml.read_text())
        if user_invoked != bool(implicit_off):
            fail(f"{p}: disable-model-invocation and agents/openai.yaml policy disagree")

# skill-map router lists every other shipped skill
MAP = "skills/meta/skill-map"
if MAP in listed:
    map_text = (ROOT / MAP / "SKILL.md").read_text()
    for p in listed:
        if p == MAP:
            continue
        target = "../../" + p.removeprefix("skills/") + "/SKILL.md"
        if f"({target})" not in map_text:
            fail(f"{MAP}/SKILL.md has no row linking {p}")
else:
    fail(f"plugin.json does not list {MAP}")

# prose files for link and em-dash checks (copied skills are exempt from the dash rule)
md_files = [p for p in ROOT.rglob("*.md")
            if not any(part in {".git", "coretan", "node_modules"} for part in p.parts)]


def slug(heading):
    s = re.sub(r"[`*_]", "", heading.strip().lower())
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def anchors(path):
    out, in_code = set(), False
    for line in path.read_text().splitlines():
        if line.startswith("```"):
            in_code = not in_code
        elif not in_code and (m := re.match(r"#{1,6}\s+(.*)", line)):
            out.add(slug(m.group(1)))
    return out


link_re = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
for f in md_files:
    in_code = False
    for n, line in enumerate(f.read_text().splitlines(), 1):
        if line.startswith("```"):
            in_code = not in_code
        if in_code:
            continue
        line_nocode = re.sub(r"`[^`]*`", "", line)
        for target in link_re.findall(line_nocode):
            if re.match(r"[a-z]+:", target) or target.startswith("<"):
                continue
            path_part, _, frag = target.partition("#")
            dest = (f.parent / path_part).resolve() if path_part else f
            if not dest.exists():
                fail(f"{rel(f)}:{n}: broken link {target}")
            elif frag and dest.suffix == ".md" and slug(frag) not in anchors(dest):
                fail(f"{rel(f)}:{n}: missing anchor {target}")
        under_vendor = any(rel(f).startswith(v + "/") for v in vendored)
        if "—" in line and not under_vendor and not rel(f).startswith("LICENSES/"):
            fail(f"{rel(f)}:{n}: em-dash in prose")

# manifests
if subprocess.run(["which", "claude"], capture_output=True).returncode == 0:
    r = subprocess.run(["claude", "plugin", "validate", "."], cwd=ROOT,
                       capture_output=True, text=True)
    out = r.stdout + r.stderr
    warnings = [l for l in out.splitlines()
                if "⚠" in l and not re.search(r"Found \d+ .*warning", l)]
    unexpected = [l for l in warnings if not re.search(r"CLAUDE(\.local)?\.md", l)]
    if r.returncode != 0:
        fail("claude plugin validate failed:\n" + out.strip())
    elif unexpected:
        fail("claude plugin validate unexpected warnings:\n" + "\n".join(unexpected))
else:
    print("skip: claude CLI not found, manifest validation not run")

if errors:
    print("\n".join(errors))
    print(f"\n{len(errors)} problem(s)")
    sys.exit(1)
print("all checks passed")
