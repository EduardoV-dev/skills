import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


HELPER = Path(__file__).resolve().parents[1] / "assets/prepare_git.py"


class PrepareGitTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(dir="/tmp/opencode")
        self.addCleanup(temporary.cleanup)
        home = Path(temporary.name)
        self.root = home / "project with spaces"
        self.root.mkdir()
        self.env = {
            **os.environ,
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "Test",
            "GIT_AUTHOR_EMAIL": "test@example.test",
            "GIT_COMMITTER_NAME": "Test",
            "GIT_COMMITTER_EMAIL": "test@example.test",
        }

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, env=self.env, text=True).strip()

    def run_setup(self, *args, target=None):
        return subprocess.run(
            [sys.executable, str(HELPER), str(target or self.root), *args],
            cwd=self.root,
            env=self.env,
            capture_output=True,
            text=True,
        )

    def test_preview_writes_nothing_and_first_run_creates_only_one_empty_commit(self):
        (self.root / "existing.txt").write_text("Keep me\n")
        plan = self.run_setup("--plan")
        self.assertEqual(plan.returncode, 0, plan.stderr)
        self.assertIn("init --initial-branch=main", plan.stdout)
        self.assertFalse((self.root / ".git").exists())

        for _ in range(2):
            result = self.run_setup()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(self.git("branch", "--show-current"), "development")
            self.assertEqual(self.git("rev-parse", "HEAD"), self.git("rev-parse", "main"))
            self.assertEqual(self.git("rev-list", "--count", "--all"), "1")
            self.assertEqual(self.git("ls-tree", "-r", "main"), "")
            self.assertEqual(self.git("status", "--porcelain"), "?? existing.txt")

    def test_unborn_branch_keeps_existing_index(self):
        self.git("init", "--initial-branch=legacy")
        source = self.root / "existing.txt"
        source.write_text("Staged content\n")
        self.git("add", "existing.txt")
        source.write_text("Unstaged content\n")

        result = self.run_setup()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.git("branch", "--show-current"), "development")
        self.assertEqual(self.git("ls-tree", "-r", "main"), "")
        self.assertEqual(self.git("show", ":existing.txt"), "Staged content")
        self.assertEqual(source.read_text(), "Unstaged content\n")

    def test_derives_development_from_main_and_keeps_existing_tips(self):
        self.git("init", "--initial-branch=main")
        self.git("commit", "--allow-empty", "-m", "Base")
        base = self.git("rev-parse", "main")
        self.git("switch", "-c", "other")
        self.git("commit", "--allow-empty", "-m", "Other work")
        other = self.git("rev-parse", "HEAD")

        result = self.run_setup()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.git("rev-parse", "HEAD"), base)
        self.git("commit", "--allow-empty", "-m", "Development work")
        development = self.git("rev-parse", "HEAD")
        self.git("switch", "other")

        result = self.run_setup()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.git("branch", "--show-current"), "development")
        self.assertEqual(self.git("rev-parse", "development"), development)
        self.assertEqual(self.git("rev-parse", "main"), base)
        self.assertEqual(self.git("rev-parse", "other"), other)

    def test_creates_missing_main_without_rewriting_existing_history(self):
        self.git("init", "--initial-branch=legacy")
        self.git("commit", "--allow-empty", "-m", "Base")
        base = self.git("rev-parse", "HEAD")

        result = self.run_setup()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.git("branch", "--show-current"), "development")
        self.assertEqual(self.git("rev-parse", "main"), base)
        self.assertEqual(self.git("rev-parse", "legacy"), base)

    def test_refuses_to_switch_with_local_changes_or_initialize_a_nested_repo(self):
        self.git("init", "--initial-branch=legacy")
        self.git("commit", "--allow-empty", "-m", "Base")
        nested = self.root / "nested"
        nested.mkdir()
        (nested / "existing.txt").write_text("Keep me\n")

        result = self.run_setup(target=nested)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("inside another Git worktree", result.stderr)
        self.assertFalse((nested / ".git").exists())

        result = self.run_setup()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Cannot switch to development", result.stderr)
        self.assertEqual(self.git("branch", "--show-current"), "legacy")
        self.assertEqual(self.git("branch", "--list"), "* legacy")
