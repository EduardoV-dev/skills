# Bootstrap a Runnable Repository

Inspect the explicit target, existing guidance, manifests, lockfile, scripts, CI, Git boundary, saved
decisions in `docs/project/README.md`, and available skills before asking. Use [migration](migration.md)
when asked to adopt EV conventions in an existing project, or [wiring](setup.md) for a wire-only
request. Preserve existing work:
for a repair, use what is already configured and touch only the requested gaps. A fully configured
repo needs no interview or changes; use the numbered stages only for bootstrap and repairs that need
choices. Do not treat a missing tool, skill, or lockfile as permission to redesign an existing repo.

## 1/5 — Repository layout

Inspect the local branch plan using [Git preparation](git.md).

Ask **monorepo or standalone?** Use Turborepo + pnpm workspaces for monorepos: private root
manifest, `pnpm-workspace.yaml` selecting `apps/*` and `packages/*`, one root lockfile, application
entry points under `apps/`, and shared packages under `packages/`. Declare actual workspace
dependencies; do not import another app's source. Use pnpm by default for new standalone repos,
with the app and tooling at the root and no workspace or Turbo configuration.

## 2/5 — Application stack

Ask in one prompt for app type, framework choices, and persistence. In the same prompt, offer
monorepo app name overrides and, for a frontend + separate backend monorepo using Prisma, the
two [Prisma ownership options](database.md). Present these choices conditionally so users can
answer them together. Reuse supplied choices.
Recommend a monorepo for separate web/API apps and keep a single app (including static Astro or
integrated Next.js) standalone when appropriate. Respect the layout decision; if a standalone
choice conflicts with a separate web/API design, show the correction in stage 4 instead of asking
the same question again. Skip frontend/backend choices that do not apply.

| Area | Choices |
| --- | --- |
| Product | Frontend, backend, or full stack |
| Frontend | React + Vite, Astro, or Next.js App Router; React integration in Astro only when selected |
| Backend | Express.js, NestJS, or Hono for a separate API; a framework's own server for a single integrated app |
| Database | None or PostgreSQL + Prisma (default when persistence is needed); use Neon only when selected |

Always generate TypeScript with strict type checking. Default to `apps/web-app` for a frontend
and `apps/api` for a separate backend. Let the user override either folder name independently.
Accept unique single-segment lowercase slugs (`[a-z0-9]+(?:-[a-z0-9]+)*`), checking for workspace
name and destination collisions before using them. Use the chosen names in workspace manifests,
commands, docs, workflow filenames, and unique job IDs. A standalone app still lives at the root.

## 3/5 — Development tooling

Ask in one prompt about Vite+ (format, lint, test), Commitlint with Conventional Commits, Husky +
lint-staged, OpenSpec, the Turborepo skill (monorepo only), and applicable
[starter package choices](dependencies.md#package-choices). Default to Vite+; if declined, use
working framework-compatible alternatives for the same checks and list them in stage 4. Always
include GitHub Actions CI and the docs/backlog structure.

## 4/5 — Review and confirm

Show the target root, named app paths, frameworks, Prisma owner and backend Compose path when
applicable, tooling, CI targets, and the Git plan. For Next.js App Router and React + Vite, use the
bundled [frontend guide](frontend-structure.md#apply-and-verify) to show each app's planned
feature-based tree and router choice. List exact runtime and development dependency
sources and project destinations. List the resolved skill paths and gaps from [skill selection](#skill-selection-during-bootstrap).
Name the exact project wiring paths (`<target>/AGENTS.md` and `<target>/.gitignore`), any approved
OpenSpec initialization, and any standalone/full stack correction. Ask once for approval and, if
optional copies resolved, ask in the same prompt which copies the user has reviewed and wants to use.
Reuse explicit approval of the same plan. If declined or important choices remain unresolved, stop
and report the missing decision. An unconfirmed optional skill is skipped, not a blocker. Do not
add a round of questions or improvise an unapproved dependency install.

## 5/5 — Build and verify

Follow this execution checklist without presenting it as additional numbered interview stages.

1. Confirm the selected skill paths still resolve and load required EV guidance before writing.
   Skip optional skills if their resolved copies changed or were not confirmed as reviewed. Prepare [Git](git.md)
   before changing project files; apply changes on `development`. Check that any starter or tooling
   command writes within the target and does not create skills or agent-specific files.
2. Use official TypeScript starters or minimal framework-native equivalents. Verify version-specific
   flags against official docs, disable nested Git and package installs for monorepo apps, remove
   conflicting starter tooling, and produce a single reproducible lockfile. Keep framework-native
   `dev` and `build` commands. Add an actual starter page or API response and a non-watch unit test.
   Apply the [feature-based frontend layout](frontend-structure.md) to new App Router and React + Vite apps.
   For persistence, follow the [database scaffold](database.md) for Prisma ownership, environment
   examples, and backend-local PostgreSQL Compose. Verify against a disposable local database only.
3. Apply the approved [app dependencies and configuration](dependencies.md#configure-the-starter)
   and [tooling, hooks and CI](tooling.md). Create `docs/project/README.md` to record confirmed
    layout (including frontend structure), stack, tooling, and package choices by app (including
    what was declined) for later repairs,
   and use the [backlog guide](../assets/backlog.md) for `docs/backlog/README.md`. Create missing
   docs without inventing product stories or replacing existing docs. Link them from the root README.
   For approved OpenSpec initialization, use the already available CLI from the target root with
   `openspec init --tools none` only if the installed version supports creating `openspec/` without
   generating skills or agent-specific files. Preserve existing `openspec/`. If the CLI or supported
   mode is unavailable, report the gap. Report missing OpenSpec workflow skills separately.
4. Apply [wiring](setup.md) and its helper check. In the root README document prerequisites, install,
   environment, start commands, local URLs, and checks. Run frozen install, format check, lint,
   typecheck, unit tests, and build; smoke-test each starter and stop any process started for that
    check. Verify the applicable [frontend layout](frontend-structure.md#apply-and-verify),
    [dependencies and integrations](dependencies.md#verification), hooks, and CI.
   Report failing or unverified steps and the exact verification commands to finish; do not call a
   partial scaffold runnable. Check that no skill or agent-specific files changed.

## Skill selection during bootstrap

Resolve matching names from shared project `.agents/skills/` and `~/.agents/skills/`; prefer the
project copy and report shadowing. Report missing required names or references before affected work.
Load full EV rules from the resolved paths. For optional skills, show the exact path in stage 4 and
load the body only after the user confirms that copy was reviewed and wants to use it. Report missing
or unreviewed optional skills and continue with EV rules and framework docs. Do not fetch a source
checkout, run a skill installer, or launch an optional skill's interview, installer, or hooks.

| Applies when | Skill(s) | Role |
| --- | --- | --- |
| All bootstraps | `ev-coding-standards`, `ev-code-rules`, `ev-typescript-rules` | Required |
| React, Next.js, NestJS, first-party JSON API, or PostgreSQL | Matching `ev-react-rules`, `ev-nextjs-rules`, `ev-nestjs-rules`, `ev-api-contracts`, or `ev-postgres` | Required for affected implementation |
| Monorepo and selected in stage 3 | `turborepo` | Optional |
| UI (including static sites) | `humanizer`, `impeccable` | Optional |
| Astro | `astro` | Optional |
| React usage, including Next.js or Astro with React | `vercel-react-best-practices`, `vercel-composition-patterns` | Optional |
| NestJS | `nestjs-best-practices` | Optional |
| Neon selected (not plain PostgreSQL) | `neon-postgres` | Optional |

Report agents that cannot read the resolved shared paths. A new session may be needed after a user
installs or reviews a different copy.
