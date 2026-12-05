# Configure Tooling, Hooks, and CI

Use the tooling confirmed in bootstrap or [migration](migration.md). For a migration, preserve
retained commands and integrate them where approved. Apply the defaults below only to approved
additions or adaptations; keep documented exceptions. Expose real `format:check`, `lint`,
`typecheck`, `test`, and `build` scripts for each new app; use equivalent existing scripts where
retained. Use non-watch tests, framework-aware TypeScript checks (including Astro files with
Astro's checker), and framework-native builds. Run CI checks without fixing files.

## Dependency ownership

| Location | Ownership |
| --- | --- |
| Monorepo root | Only approved `@commitlint/cli`, `@commitlint/config-conventional`, `husky`, `lint-staged`, and `turbo` as direct tooling dependencies. Also own hook files, the workspace manifest and the lockfile. |
| `packages/tooling/` | Own shared development tooling (including Vite+ and TypeScript) and export extendable formatting, linting, test, and TypeScript base configs. Use explicit workspace dependencies and invoke tooling from the owning app/package's working directory. Verify bin resolution with pnpm's normal isolated install; do not assume tooling in a sibling package is on PATH. |
| `apps/<app>/` and other packages | Own runtime/framework dependencies and app/package-specific config overrides. Use the framework's dev/build and framework-specific checks from their owning workspace. |
| Standalone root | Own the single app, its configs, and all selected tooling. Do not add `packages/tooling/`, `pnpm-workspace.yaml`, or Turbo. |

If using Vite+, use staged-file formatting/linting and non-watch Vite+ tests, while preserving native
Next.js, Astro, and backend dev/build scripts. Confirm the selected versions and syntax support the
files in scope; use compatible tooling for any unsupported formats or framework checks. Do not add
Vite+ Git hooks or a second task runner when Husky or Turbo already owns those jobs.

## Commit hooks

- With Husky + lint-staged selected, run lint-staged once from the Git root. Use its closest-config
  selection in a monorepo: scope each app/package to its own files and extend shared config from
  `packages/tooling/` as needed. Format and lint only staged files; run typecheck, unit tests, and
  any package-owned build once per touched workspace where applicable. Do not pass filenames to
  whole-workspace commands. Sequence mutating tasks that act on the same files.
- Keep **all application builds** in `pre-commit` after lint-staged succeeds so an app isn't built
  twice. Build every app under `apps/`, even for a package-only commit; Turbo `build` should use
  `dependsOn: ["^build"]` for upstream package build tasks. A standalone repo builds the root app once.
- If Commitlint and Husky are both enabled, use conventional config and call
  `pnpm exec commitlint --edit "$1"` in `commit-msg`; use the chosen package manager in standalone
  repos. Keep CI's `HUSKY=0`. Reuse working hooks on repair rather than running a forceful initializer.

Use the [monorepo hook](../assets/hooks/pre-commit-monorepo) or
[standalone hook](../assets/hooks/pre-commit-standalone) as `.husky/pre-commit`. Adapt the
standalone example if the project uses another package manager.

Verify with a disposable repo: lint-staged failure stops before builds; any application build
failure blocks the commit; successful monorepo runs include every app and standalone runs build once.

## Pull request CI

Adapt the [API workflow example](../assets/ci/ci-api.yml) and copy the shared
[composite action](../assets/ci/detect-ci-changes/action.yml) and
[detector](../assets/ci/detect-ci-changes/detect.sh) to `.github/actions/detect-ci-changes/`.

Create `.github/workflows/ci-<app>.yml` per app, or one named workflow for a standalone app. Give
every job both a repo-unique YAML ID and a repo-unique display name; check existing workflows for
collisions. Run on `pull_request` to `staging` and `main` for new setups; use established branches
and preserve required check names when adapting existing CI.
Use read-only contents permission, no persisted checkout credentials, an explicit timeout, and
concurrency keyed by workflow and PR number with cancellation. Use supported action versions, pin
the runtime/package manager, and use a frozen lockfile install.

Start the job on every applicable PR to keep required checks visible. After checkout, use a shared
local composite action under `.github/actions/` to compare the PR base SHA with the checked-out
merge commit. Fetch enough history to resolve the base (full history is the safe default). Scope
change detection to the app, its actual transitive workspace dependencies (including tooling or
database when consumed), shared root inputs such as lockfile, workspace and Turbo config, and the
relevant workflow and composite action. Use the chosen app name and actual paths. Include
`packages/database/` only for apps that depend on it, directly or transitively. Treat a bad Git
comparison as failure, not unaffected; e.g. `git diff --quiet` exit 1 means changes and a
higher code is an error. Use argument arrays and literal pathspecs rather than shell interpolation
of GitHub inputs. For standalone, use its actual root source and verification input paths.

Gate package-manager setup, runtime setup, install, and each expensive check on
`steps.changes.outputs.affected == 'true'`. Run format check, lint, typecheck, unit tests, and build
using `pnpm exec turbo run <task> --filter='<actual-package-name>...'` for a monorepo, and root scripts
for standalone. Use explicit scripts for applicable tasks; a silently missing Turbo script is not a
passing check. Check workflow syntax, including the local action, and exercise app-only changes,
shared dependency changes, unrelated paths, and a bad base SHA. Report whether GitHub actually ran it.
