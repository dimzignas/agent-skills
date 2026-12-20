"""Offline tests for scripts/sync_upstream.py, using a local git repo as upstream."""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import sync_upstream

GIT_ENV = {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
           "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}


class FileAddedOnBothSides(unittest.TestCase):
    """A patched skill gains the same new file locally and upstream."""

    def sync(self, local_text, *flags):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        up, root = Path(tmp.name, "up"), Path(tmp.name, "root")
        (up / "skill").mkdir(parents=True)
        (root / "skill").mkdir(parents=True)

        def git(*args):
            return subprocess.run(["git", *args], cwd=up, check=True,
                                  capture_output=True, text=True).stdout.strip()

        with mock.patch.dict(os.environ, GIT_ENV):
            git("init", "-q")
            for d in (up, root):
                (d / "skill/SKILL.md").write_text("base\n")
            git("add", ".")
            git("commit", "-qm", "A")
            (root / "vendor.json").write_text(json.dumps({
                "upstream": {"repo": str(up), "commit": git("rev-parse", "HEAD")},
                "skills": [{"path": "skill", "upstream_path": "skill", "patched": True}]}))
            (up / "skill/new.md").write_text("upstream\n")
            git("add", ".")
            git("commit", "-qm", "B")
            (root / "skill/new.md").write_text(local_text)
            out = io.StringIO()
            with mock.patch.object(sync_upstream, "ROOT", root), \
                    mock.patch.object(sys, "argv", ["sync_upstream.py", *flags]), \
                    contextlib.redirect_stdout(out):
                sync_upstream.main()
        return (root / "skill/new.md").read_text(), out.getvalue()

    def test_different_content_is_a_conflict_that_keeps_both(self):
        text, out = self.sync("local\n")
        self.assertIn("<<<<<<< local\nlocal\n", text)
        self.assertIn("upstream\n>>>>>>> upstream\n", text)
        self.assertIn("- `skill/new.md`", out)

    def test_same_content_is_not_a_conflict(self):
        text, out = self.sync("upstream\n")
        self.assertEqual(text, "upstream\n")
        self.assertNotIn("## Conflicts", out)

    def test_dry_run_reports_the_conflict_and_changes_nothing(self):
        text, out = self.sync("local\n", "--dry-run")
        self.assertEqual(text, "local\n")
        self.assertIn("- `skill/new.md`", out)


if __name__ == "__main__":
    unittest.main()
