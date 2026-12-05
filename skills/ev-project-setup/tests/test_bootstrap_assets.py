import os
import subprocess
import tempfile
import unittest
from pathlib import Path


ASSETS = Path(__file__).resolve().parents[1] / "assets"


class ChangeDetectionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(dir="/tmp/opencode")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.git("init", "--quiet")
        self.base = self.snapshot()

    def git(self, *arguments):
        return subprocess.check_output(
            ["git", "-c", "user.name=Test", "-c", "user.email=test@example.test", *arguments],
            cwd=self.root,
            text=True,
        ).strip()

    def snapshot(self):
        self.git("add", "--all")
        commit = self.git("commit-tree", self.git("write-tree"), "-m", "CI fixture")
        self.git("update-ref", "HEAD", commit)
        return commit

    def detect(self, *, base=None, paths="apps/api\npackages/shared config"):
        output = self.root / ".git/ci-output"
        output.unlink(missing_ok=True)
        result = subprocess.run(
            ["bash", str(ASSETS / "ci/detect-ci-changes/detect.sh")],
            cwd=self.root,
            env={
                **os.environ,
                "BASE_SHA": self.base if base is None else base,
                "WATCH_PATHS": paths,
                "GITHUB_OUTPUT": str(output),
            },
            capture_output=True,
            text=True,
        )
        return result, output.read_text() if output.exists() else ""

    def test_scopes_checks_to_app_and_shared_inputs(self):
        cases = (
            ("apps/web/index.ts", "false"),
            ("apps/api/index.ts", "true"),
            ("packages/shared config/base.json", "true"),
        )
        for path, expected in cases:
            with self.subTest(path=path):
                changed = self.root / path
                changed.parent.mkdir(parents=True, exist_ok=True)
                changed.write_text("changed\n")
                self.snapshot()
                result, output = self.detect()
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(output, f"affected={expected}\n")
                changed.unlink()

    def test_missing_base_fails_without_reporting_unaffected(self):
        result, output = self.detect(base="0" * 40)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(output, "")


class PreCommitTests(unittest.TestCase):
    def test_build_runs_after_lint_staged_and_failure_stops_commit(self):
        with tempfile.TemporaryDirectory(dir="/tmp/opencode") as temporary:
            root = Path(temporary)
            pnpm = root / "pnpm"
            pnpm.write_text(
                '#!/bin/sh\nprintf "%s\\n" "$*"\n'
                'if [ "$2" = lint-staged ]; then exit "$LINT_STATUS"; fi\n'
                'exit "$BUILD_STATUS"\n'
            )
            pnpm.chmod(0o755)

            for layout, build in (
                ("monorepo", "exec turbo run build --filter=./apps/*"),
                ("standalone", "run build"),
            ):
                for lint_status, build_status in ((0, 0), (0, 9), (4, 0)):
                    with self.subTest(layout=layout, lint=lint_status, build=build_status):
                        result = subprocess.run(
                            ["sh", str(ASSETS / f"hooks/pre-commit-{layout}")],
                            env={
                                **os.environ,
                                "PATH": f"{root}{os.pathsep}{os.environ['PATH']}",
                                "LINT_STATUS": str(lint_status),
                                "BUILD_STATUS": str(build_status),
                            },
                            capture_output=True,
                            text=True,
                        )
                        expected_commands = ["exec lint-staged"]
                        if not lint_status:
                            expected_commands.append(build)

                        self.assertEqual(result.stdout.splitlines(), expected_commands)
                        self.assertEqual(result.returncode, lint_status or build_status)
