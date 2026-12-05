# Prepare Local Git Branches

Use this for bootstrap, migration, and repairs that write project files. A wire-only refresh and
the wiring helper's `--check` do not initialize Git or switch branches.

1. During layout inspection, run `python3 <setup-skill>/assets/prepare_git.py "<project-root>" --plan`.
   Use the explicit existing target directory. The helper refuses a directory inside another
   worktree rather than creating nested Git metadata or changing the enclosing repository.
2. In `4/5 — Review and confirm`, show any initialization, new branch starting points, the branch
   switch, and the empty initial commit when required. For migration, inspect the intended target
   branch or starting commit; stop if it does not contain the project state the user wants to migrate.
3. At the start of stage 5, recheck the Git plan. If it still matches the approved plan, run the
   helper without `--plan` before installs, scaffold writes, or moving files. Stop on Git errors.
   On success, verify that local `main` exists and `development` is checked out. Leave it checked out.

| Project state | Branch behavior |
| --- | --- |
| No repository | Initialize with `main`; create one empty local commit, then switch to a new `development`. |
| Git initialized, no commits or refs | Use `main` for the same empty initial commit. Do not stage or include existing files. |
| Existing history | Preserve existing branch tips. Create missing `main` at the current commit; create missing `development` from local `main`. |
| Already on `development` | Keep local changes in place; plan only a missing `main`, if needed. |

Do not carry staged, unstaged, or untracked changes across an existing branch switch. If Git refuses
to switch (for example, `development` is checked out in another worktree), report the error and stop.
Do not stash, force checkout, reset, or bypass Git commit hooks or signing. If Git needs identity or
signing setup, report the failure and let the user resolve it before proceeding. Keep project changes
uncommitted and do not fetch or push as part of setup.
