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
| Frontend | React (Vite), Astro, or Next.js; React integration in Astro only when selected |
| Backend | Express.js, NestJS, or Hono for a separate API; a framework's own server for a single integrated app |
| Database | None or PostgreSQL + Prisma (default when persistence is needed); use Neon only when selected |

Always generate TypeScript with strict type checking. Default to `apps/web-app` for a frontend
and `apps/api` for a separate backend. Let the user override either folder name independently.
Accept unique single-segment lowercase slugs (`[a-z0-9]+(?:-[a-z0-9]+)*`), checking for workspace
name and destination collisions before using them. Use the chosen names in workspace manifests,
commands, docs, workflow filenames, and unique job IDs. A standalone app still lives at the root.

## 3/5 — Development tooling

Ask in one prompt about Vite+ (format, lint, test), Commitlint with Conventional Commits, Husky +
lint-staged, OpenSpec, and the Turborepo skill (monorepo only). Default to Vite+; if declined, use
working framework-compatible alternatives for the same checks and list them in stage 4. Confirm the
target agent here if not known. Always include GitHub Actions CI and the docs/backlog structure.

## 4/5 — Review and confirm

Show the target root, named app paths, frameworks, Prisma owner and backend Compose path when
applicable, tooling, CI targets, and the Git plan. Show the planned external installs with their
sources (repository or package), install scope, and target agent. Include Codex Impeccable hooks for
UI projects unless explicitly declined, project wiring writes (`AGENTS.md` and `.gitignore`), any
approved OpenSpec initialization, and any standalone/full stack correction. Ask once for approval,
or reuse explicit approval of the same plan. If declined or important choices remain unresolved,
stop and report the missing decision. Do not add a round of questions, improvise an unapproved
install, or run an interactive installer.

## 5/5 — Build and verify

Follow this execution checklist without presenting it as additional numbered interview stages.
Prepare [Git](git.md) first; only start project changes once `development` is checked out.

1. Resolve existing skills; install missing approved skills in the target's scope using the table
   below. Load full EV core and applicable domain/technology rules before affected scaffolding.
   Confirm installers will not resolve the target to an ancestor. Never overwrite installed skills.
2. Use official TypeScript starters or minimal framework-native equivalents. Verify version-specific
   flags against official docs, disable nested Git and package installs for monorepo apps, remove
   conflicting starter tooling, and produce a single reproducible lockfile. Keep framework-native
   `dev` and `build` commands. Add an actual starter page or API response and a non-watch unit test.
   For persistence, follow the [database scaffold](database.md) for Prisma ownership, environment
   examples, and backend-local PostgreSQL Compose. Verify against a disposable local database only.
3. Apply [tooling, hooks and CI](tooling.md). Create `docs/project/README.md` to record confirmed
   layout, stack, tooling (including what was declined), and selected agent for later repairs,
   and use the [backlog guide](../assets/backlog.md) for `docs/backlog/README.md`. Create missing
   docs without inventing product stories or replacing existing docs. Link them from the root README.
   If OpenSpec is approved and available, run `openspec init` from the target root once, selecting the
   approved agent (`openspec init --tools <tool-id>` for supported noninteractive use). If approved
   but unavailable, use the catalog CLI (`@fission-ai/openspec`) via a project-safe one-off runner,
   or report the gap. Preserve existing `openspec/` and agent instructions; never force reinitialize.
4. Apply [wiring](setup.md) and its helper check. In the root README document prerequisites, install,
   environment, start commands, local URLs, and checks. Run frozen install, format check, lint,
   typecheck, unit tests, and build; smoke-test each starter and stop any process started for that
   check. Validate hooks and CI as described in the tooling reference. Report failing or unverified
   steps and the exact commands to finish; do not call a partial scaffold runnable.

## Skill selection during bootstrap

Use these packaged catalog entries without finding the source checkout. Combine matching rows and
deduplicate by skill name. Reuse readable installed skills for the selected agent, including reviewed
copies the user preinstalled, and report shadowing. Use
`npx --yes skills add <source> --skill <names> --agent <agent-id> -y` from the target root
for missing entries that use Skills CLI. Check supported IDs and CLI options before running;
provider IDs can differ between installers. Do not use global flags or install for every agent.
Codex design hooks are the UI-specific addition below, even when using a different agent for the
rest of the project skills.

| Applies when | Skill(s) | Catalog source / installer |
| --- | --- | --- |
| All bootstraps | `ev-coding-standards`, `ev-code-rules`, `ev-typescript-rules` | `EduardoV-dev/my-skills` |
| React, Next.js, NestJS, first-party JSON API, or PostgreSQL | Matching `ev-react-rules`, `ev-nextjs-rules`, `ev-nestjs-rules`, `ev-api-contracts`, or `ev-postgres` | `EduardoV-dev/my-skills` |
| Monorepo and selected in stage 3 | `turborepo` | `vercel/turborepo` |
| UI (including static sites) | `humanizer` | `blader/humanizer` |
| UI (including static sites) | Impeccable and [Codex design hooks](impeccable.md) | `npx --yes impeccable install -y --providers=codex --scope=project` |
| Astro | `astro` | `withastro/agent-skills` |
| React usage, including Next.js or Astro with React | `vercel-react-best-practices`, `vercel-composition-patterns` | `vercel-labs/agent-skills` |
| NestJS | `nestjs-best-practices` | `kadajett/agent-nestjs-skills` |
| Neon selected (not plain PostgreSQL) | `neon-postgres` | `neondatabase/agent-skills` |

Verify the resulting skill files resolve for the selected agent; a new session may be needed for
discovery. During bootstrap read applicable installed bodies and references from their resolved
paths if necessary. Do not start optional third-party interviews or install other extra hooks.
