"""Plan or prepare the target's local main and development branches."""

import argparse
import os
import shlex
import subprocess
import sys
from pathlib import Path


def run_git(root, *arguments, check=True):
    result = subprocess.run(
        ["git", "--no-optional-locks", *arguments],
        cwd=root,
        capture_output=True,
        text=True,
        env={**os.environ, "LC_ALL": "C"},
    )
    if check and result.returncode:
        raise ValueError(result.stderr.strip() or f"Git failed: {shlex.join(arguments)}")

    return result


def plan_git(root):
    git_overrides = ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE")
    if any(name in os.environ for name in git_overrides):
        raise ValueError("Run without Git repository or index environment overrides.")

    repository = run_git(root, "rev-parse", "--show-toplevel", check=False)
    switch = ("switch", "--no-guess", "--no-overwrite-ignore")
    initial_commit = ("commit", "--allow-empty", "--only", "-m", "chore: initialize repository")
    if repository.returncode:
        has_git_marker = any(os.path.lexists(directory / ".git") for directory in (root, *root.parents))
        if has_git_marker or "not a git repository" not in repository.stderr:
            raise ValueError(repository.stderr.strip())
        return [("init", "--initial-branch=main"), initial_commit, (*switch, "-c", "development")]

    git_root = Path(repository.stdout.rstrip("\n")).resolve()
    if git_root != root:
        raise ValueError(f"Target is inside another Git worktree: {git_root}. Select the project root.")

    git_dir = Path(run_git(root, "rev-parse", "--absolute-git-dir").stdout.rstrip("\n"))
    active_operations = (
        "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply",
        "sequencer", "BISECT_START",
    )
    if any((git_dir / name).exists() for name in active_operations):
        raise ValueError("Finish the in-progress Git operation before setup.")

    current_branch = run_git(root, "symbolic-ref", "--quiet", "HEAD", check=False).stdout.strip()
    head = run_git(root, "rev-parse", "--verify", "--quiet", "HEAD^{commit}", check=False)
    if head.returncode:
        history = run_git(root, "for-each-ref", "--count=1", "refs/heads", "refs/remotes", "refs/tags")
        if not current_branch or history.stdout:
            raise ValueError("HEAD has no commit but refs exist or HEAD is invalid; select a committed branch first.")
        commands = []
        if current_branch != "refs/heads/main":
            commands.append(("symbolic-ref", "HEAD", "refs/heads/main"))
        return [*commands, initial_commit, (*switch, "-c", "development")]

    branches = set(run_git(root, "for-each-ref", "--format=%(refname)", "refs/heads").stdout.splitlines())
    commands = []
    if "refs/heads/main" not in branches:
        commands.append(("branch", "main", head.stdout.strip()))

    if current_branch != "refs/heads/development":
        status = run_git(root, "status", "--porcelain", "--untracked-files=all", "--ignore-submodules=none")
        if status.stdout:
            raise ValueError("Cannot switch to development with staged, unstaged, or untracked changes.")
        if "refs/heads/development" in branches:
            commands.append((*switch, "development"))
        else:
            commands.append((*switch, "--no-track", "-c", "development", "refs/heads/main"))

    return commands


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Existing, explicit target directory")
    parser.add_argument("--plan", action="store_true", help="Print planned commands without changing Git state")
    arguments = parser.parse_args()

    try:
        root = arguments.project.resolve(strict=True)
        if not root.is_dir():
            raise ValueError(f"Expected a project directory: {root}")
        commands = plan_git(root)
        if arguments.plan:
            for command in commands:
                print(shlex.join(("git", "-C", str(root), *command)))
        else:
            for command in commands:
                run_git(root, *command)
        if not arguments.plan or not commands:
            print(f"Local main exists; development is checked out in {root}")
    except (OSError, ValueError) as error:
        print(f"EV Git setup: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
