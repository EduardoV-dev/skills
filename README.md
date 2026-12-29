# My Skills

A collection of reusable agent skills for code generation, review, and task-specific workflows in
any project, plus a catalog of useful skills from other authors. Coding and review share the same
rules: standards apply before implementation, not only when a review is requested.

## Install from a reviewed revision

For a project-scoped install, review the selected skills and their bundled files at a specific commit.
From the target project, replace `REVIEWED_COMMIT_SHA` with the full commit hash and select only the
skills and agent you need. For example, for OpenCode:

```bash
npx skills add EduardoV-dev/skills@REVIEWED_COMMIT_SHA --agent opencode --skill ev-project-setup
```

Bootstrap reuses installed skills and shows its app and tooling dependency plan for approval.
If `npx skills update` flags `ev-project-setup`, decline the update pending review. The warning is
published by skills.sh; source changes need to be published and re-audited before the rating can change.

## Bootstrap a new repository

From the target directory, install the setup and required EV skills at a reviewed commit:

```bash
npx skills add EduardoV-dev/skills@REVIEWED_COMMIT_SHA --agent universal --copy \
  --skill ev-project-setup --skill ev-coding-standards --skill ev-code-rules --skill ev-typescript-rules
```

Add the [EV companions](#install-coding-rule-skills) that apply to the planned stack. Restart your
agent and ask: **“Use ev-project-setup to bootstrap this repository.”** The skill shows
five numbered stages: **1/5 layout**, **2/5 stack**, **3/5 tooling**,
**4/5 confirmation**, and **5/5 build and verification**. It asks at most four times, skips known
decisions, and repairs only missing setup on reruns.
Stage 3 also offers [recommended starter packages](skills/ev-project-setup/references/dependencies.md).
New React + Vite and Next.js apps always enable React Compiler, and new APIs always serve Scalar
documentation at `/docs` from their OpenAPI contract.
New Next.js App Router and React + Vite apps use the bundled
[feature-based frontend layout](skills/ev-project-setup/references/frontend-structure.md), adapted
from Bulletproof React. The installed guide contains the setup rules; no upstream lookup is needed.

Choose a standalone TypeScript app or a Turborepo + pnpm monorepo with `apps/` and `packages/`.
Monorepo app names default to `web-app` and `api` when applicable and can be overridden. In a
frontend + backend monorepo, Prisma can live in the backend or in `packages/database/`; the local
PostgreSQL Compose file lives in the backend directory.
The starter includes scoped CI, project docs and backlog, and optional OpenSpec and Git hooks.
Setup ensures local `main` and `development` exist and applies changes on `development`. Repos
without commits get one empty initial commit on `main`. Setup reuses shared skills and reports
missing optional skills without blocking the scaffold. Use the [manual catalog](CATALOG.md) for
optional skills and [Codex design hooks](CATALOG.md#impeccable-design-hooks). Stage 4 shows the exact
project paths for `AGENTS.md` and `.gitignore` before writing.
See the [bootstrap workflow](skills/ev-project-setup/references/bootstrap.md).

## Migrate an existing repository

Ask: **“Use ev-project-setup to migrate this repository to the EV structure.”** The skill uses the
same five stages, detects your current stack, and asks which tools to **keep, adapt, or replace**.
For example, you can keep ESLint, Prettier, and Jest while moving apps into `apps/` and shared
packages into `packages/`. Review the proposed moves and tooling changes before the skill applies
them and compares verification results with the existing setup. See the
[migration workflow](skills/ev-project-setup/references/migration.md).

## Wire skills into an existing project

1. From the target project, install the setup skill and coding core in the shared skill path:

   ```bash
   npx skills add EduardoV-dev/skills@REVIEWED_COMMIT_SHA --agent universal --copy \
     --skill ev-project-setup \
     --skill ev-coding-standards \
     --skill ev-code-rules
   ```

   Select the technology companions your project needs; see [available companions](#install-coding-rule-skills).
   Existing global installations can also supply these skills; a second installation is not required.
2. Quit and restart your agent, then ask: **“Use ev-project-setup to wire the installed skills into
   this project.”** It resolves available skills, checks project guidance, and adds one managed block
   to the project's root `AGENTS.md`, preserving unrelated instructions. It also ensures the project's
   `.gitignore` contains `__pycache__/` and `*.py[cod]` to exclude Python skill artifacts.
3. Start a fresh session (quit and restart OpenCode). Request your normal task: matching skills must
   load before work, including coding standards before edits and relevant rules when scope changes.

The block loads file- and technology-scoped rules before affected edits, and workflows when the
requested task matches their descriptions. New installed skills can apply without rewriting the
loader. Project-local skills take precedence; missing required guidance and policy
conflicts are surfaced before affected edits. Setup does not silently install or overwrite skills.

EV skills can be used alongside third-party skills without requiring them. Applicable compatible
instructions compose; instruction hierarchy and project guidance still apply. If instructions cannot
be reconciled, the agent identifies the conflict and requests a decision before the affected action.
Existing EV rules remain in force.

Installed skills are self-contained: the agent loads their bundled rules and references directly.
Normal coding, review, check/fix, and project wiring do not require a clone of this repository,
search for its local path, or inspect its Git state. References resolve relative to each selected
installed skill; unavailable source revisions do not block work.

The helper can also maintain/check the block directly once the core skills are available:

```bash
python3 <installed-ev-project-setup>/assets/setup_project.py "/path/to/project"
python3 <installed-ev-project-setup>/assets/setup_project.py "/path/to/project" --check
```

It requires Python 3 and an existing target directory. `--check` is read-only and returns 1 for
missing/outdated wiring or ignore entries, or errors. The helper manages instructions and these two
ignore entries; it does not verify skill availability or agent compliance.
See [setup and behavioral checks](skills/ev-project-setup/references/setup.md).
This adapter applies to agents that read `AGENTS.md`; other instruction formats need their own adapter.
The global OpenCode setup below is separate and remains useful for personal defaults across projects.

Shared formatting rules include [`general-logical-code-grouping`](skills/ev-code-rules/references/logical-code-grouping.md):
separate meaningful processing phases while keeping related statements together. Setup and pre-coding
inspect the target project's existing formatter/linter for compatible enforcement; semantic grouping
uses coding judgment during implementation and is assessed fully during requested reviews.

## Global coding standards

For optional checkout-backed global OpenCode setup, use a stable local checkout of
`EduardoV-dev/skills` (formerly `EduardoV-dev/my-skills`) on `main`. The links point to the live
checkout, so review incoming changes before pulling or requesting an update. The updater fetches
the latest `main`, and its metadata/link validation runs after the pull. Use the
[reviewed project install](#install-from-a-reviewed-revision) to stay on a specific revision.
From the checkout root:

```bash
git pull --ff-only origin main
python3 skills/ev-coding-standards/assets/manage.py setup
```

Setup links every maintained skill into `~/.agents/skills/` and maintains one delimited loader block
in the existing global `~/.config/opencode/AGENTS.md`. It preserves unrelated content and refuses installation collisions.
Rerunning setup is safe; it removes only retired skill and command links owned by this checkout,
including broken retired command links in OpenCode's `commands/` and `command/` directories.
The global loader resolves installed skills without embedding this checkout's absolute path.
Python 3 and Git are required; Skills CLI discovery additionally requires Node/npm.

**Quit and restart OpenCode after setup or update.** Skill discovery does not load rule bodies:
the global loader requires `ev-coding-standards` before code edits. It selects complete general,
frontend/backend, and applicable technology rules based on actual scoped usage, including
`ev-api-contracts` for API implementation. The same standards are reused for review.
Project-local same-name skills still take precedence and are reported explicitly; policy conflicts
and missing required guidance must be resolved before affected edits. Unknown technologies are
coverage gaps, not permission to invent rules. Other agents can discover `~/.agents/skills/`, but
need their own global-instruction adapter to require loading before editing.

Ask the matching skill in natural language for standards checks, cleanup, simplification, or updates.
Only an explicitly requested checkout-backed setup/update needs source Git access. Keep that checkout on `main`; setup can expose
uncommitted changes and reports its dirty state. Update refuses dirty, diverged, or unpublished work.
For standalone installed copies, the agent reports that the repository update helper is unavailable
and requests reinstallation through the original installer/scope; it does not search for or clone a
separate checkout. If validation fails after pulling, the revision remains checked out for manual
repair; no automatic reset is performed. Loaded instructions can remain stale until restart.

### Maintain rules manually

1. Edit the owning skill under `skills/`, following `AGENTS.md`. Align affected references, templates,
   examples, contracts, tests, and documentation; preserve existing exceptions and unrelated work.
2. Run the verification commands below and inspect the diff. Commit/publish only when intended.
3. Update installations through their existing installation method, then restart the agent. Existing
   checkout-backed symlinks expose edited files immediately, but running sessions retain loaded text.

### Verify the setup

```bash
python3 skills/ev-coding-standards/assets/manage.py validate
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/ev-coding-standards/tests
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/ev-project-setup/tests
npx skills add . --list
```

The setup tests use temporary homes and local Git remotes. They verify preservation/idempotence,
collision handling, portable loaders, retired-command cleanup, and safe synchronization. Agent rule selection
and semantic conflict resolution require behavioral verification; metadata checks cannot prove them.
Project wiring tests additionally cover byte-preserving updates, malformed markers, symlinks,
paths containing spaces, and read-only drift detection.

## Product QA

Use [`ev-product-qa`](skills/ev-product-qa/SKILL.md) to plan or run Playwright QA for an OpenSpec
change, a diff, or app modules. It checks user-facing requirements and edge cases, saves plans and
results under the Git-ignored `.qa/` directory, and asks whether to remove or keep the data created
during each round.

Start with: **“Use ev-product-qa to plan QA for this change.”** Ask it to run the plan after reviewing
it.

## Code cleanup

Install the cleanup skills alongside the EV coding core:

```bash
npx skills add EduardoV-dev/my-skills \
  --skill ev-coding-standards --skill ev-code-rules \
  --skill ev-dead-code --skill ev-code-simplification
```

Ask `ev-dead-code` to find or remove unused code, or `ev-code-simplification` to find or remove
duplication and simplify existing code. Finding candidates is read-only; removal requires a request.
Both retain uncertain cases and report verification gaps. Installed third-party skills are optional.

## API implementation rules

Install `ev-api-contracts` to standardize first-party JSON API envelopes, optimistic locking, and pagination:

```bash
npx skills add EduardoV-dev/my-skills --skill ev-api-contracts
```

The skill requires shared `ApiError`/`ApiResponse<T>` contracts, wrapped offset/cursor pages, and
validated extensible cursor utilities. Before implementing pagination, it recommends a strategy and
waits for your choice. Related coding rules live in `ev-code-rules`'s backend rules and
`ev-typescript-rules`; neither requires this implementation skill to be installed.
Cursor metadata requires `nextCursor: string | null` and `resetCursor: boolean`; true invalidates the
current pagination chain and tells clients to discard accumulated pages/cursors and restart without
a cursor. Ordinary empty/final pages use false; backward navigation adds `prevCursor` only on request.
Health-check endpoints, including liveness/readiness, return the shared `HealthResponse` directly:
`{ status: "ok" | "degraded" | "down", checks: Record<string, "up" | "down"> }`.
All checks up yields HTTP 200; mixed or all-down results yield HTTP 503. Health responses do not use
the ordinary envelope; `ApiResponse<T>` stays strict for ordinary endpoints.

Choose the simplest concurrency mechanism that preserves the business invariant: standard updates for
acceptable last-write-wins, atomic relative or conditional updates for database invariants, optimistic
locking for stale user edits, and transactions with pessimistic locking when needed for dependent work.
Optimistic locking always uses an integer `version` column. Protected updates, including PATCH, require
the last-read `lastKnownVersion`. The database matches identity, authorization scope, and version in one
write that increments and returns the persisted version. Stale versions return HTTP 409 with a refresh
instruction, preserving existing access/not-found policy. Keep timestamps separate from locking. See the
[optimistic-locking contract](skills/ev-api-contracts/references/optimistic-locking.md)
and [NestJS DTO example](skills/ev-nestjs-rules/references/http.md#require-an-optimistic-locking-token-on-updates).

## Install coding rule skills

From the target project, use a reviewed commit for interactive selection:

```bash
npx skills add EduardoV-dev/skills@REVIEWED_COMMIT_SHA --agent universal --copy
```

Select **`ev-code-rules`** and only the technology companions the project needs. The CLI does not
automatically select the core when you select a companion.

| Skill | Coverage |
| --- | --- |
| `ev-code-rules` | General code/security rules and frontend/backend rules |
| `ev-typescript-rules` | TypeScript contracts, narrowing, and environment-module conventions |
| `ev-react-rules` | React components, hooks, state, safe rendering, and applicable UI testing |
| `ev-nextjs-rules` | Next.js routes, rendering, Server Actions, and client/server environment boundaries |
| `ev-nestjs-rules` | NestJS plural grouping, validated body DTOs, optimistic locking, global validation, `/api`, OpenAPI/Scalar at `/docs`, health contracts, injected-service naming, and test ownership |
| `ev-api-contracts` | First-party JSON APIs, optimistic locking, and pagination |
| `ev-postgres` | PostgreSQL timestamp precision, optimistic and pessimistic locking, and transaction boundaries |

For explicit selection, for example in a React + TypeScript project:

```bash
npx skills add EduardoV-dev/skills@REVIEWED_COMMIT_SHA --agent universal --copy \
  --skill ev-code-rules \
  --skill ev-typescript-rules \
  --skill ev-react-rules
```

List skills without installing:

```bash
npx skills add EduardoV-dev/skills --list
```

Before publishing, verify discovery locally from this repository with `npx skills add . --list`.

## How coding rules are selected

`ev-coding-standards` loads general rules and applicable frontend, backend, and technology rules based
on the code being changed. Explicit standards checks use the same rules; use other skills for functional
code reviews. Load newly applicable guidance when the scope changes, and run relevant project checks.

Skill selection follows the task's intended changes, resolved from the request and relevant context.
Prose-only documentation and skill-instruction edits use matching task guidance without unrelated
application coding rules.
Selection follows changed behavior and contracts, not file extensions: executable examples, runtime
configuration, schemas, and API contracts can still require coding/domain rules. Mixed tasks load rules
for affected responsibilities. Reuse unchanged guidance; implementation does not trigger automatic
mini-reviews or per-rule review bookkeeping. Formal review requires an explicit request.

See [implementation checks](skills/ev-code-rules/references/generation-review.md) and
[workflow verification](skills/ev-code-rules/references/generation-verification.md).

## Repository layout

- `skills/` — skills maintained in this repository. Each skill lives in its own directory and starts with `SKILL.md`.
- `CATALOG.md` — links and install commands for third-party skills; upstream repositories remain the source of truth.

All maintained skills use the `ev-` prefix, with matching directory and frontmatter names.

See [CATALOG.md](CATALOG.md) to add a third-party entry.
