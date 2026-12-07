# Migrate an Existing Project

Use the same five-stage interview as [bootstrap](bootstrap.md). Inspect only until stage 4 is
approved. Keep real apps, runtime behavior, and working tooling by default. A repair fills only
requested gaps; [wiring alone](setup.md) skips the interview and migration.

## 1/5 — Repository layout

Inspect Git status (including untracked files), project guidance, manifests, and workspace boundaries.
Show the current layout and the proposed source-to-destination mapping. Ask whether to keep the
layout or adopt the applicable EV layout: an app at the root for standalone, or `apps/` and
`packages/` in a Turborepo + pnpm workspace. Keep unrelated paths in place. Report confirmed layout
choices without asking again. Detect destination collisions and overlapping local changes before moves.
Inspect the local branch plan using [Git preparation](git.md).

## 2/5 — Application stack

Report detected app names, shared packages, frameworks, language, database/ORM, and Prisma owner.
Preserve them unless the user requests a change. Ask once if an app boundary, rename, or requested
stack change is unresolved; use the [Prisma ownership choices](database.md) for an approved move
or addition. Do not treat bootstrap defaults as a request to convert existing source or data.
For Next.js App Router and React + Vite, inspect the active router or entry point, source layout,
and aliases. Treat adopting [feature-based frontend structure](frontend-structure.md) as distinct
from moving an app into `apps/`; a workspace move alone does not authorize rearranging app internals.

## 3/5 — Development tooling

Show detected package manager and lockfile, task runner, formatter, linter, type checker, tests,
hooks, commit rules, CI, and backlog/spec tools. Ask once what to **keep**, **adapt**, or **replace**,
including which missing integrations to add. For each tool whose choice is already known, report
the decision. If nothing needs a choice, show the stage without prompting.

| Decision | Action |
| --- | --- |
| Keep (default) | Preserve the tool, its configuration, and commands. |
| Adapt | Keep the tool and update approved config locations, working directories, or script wiring for the new layout. |
| Replace | Name the successor and which dependencies, config, and commands would be removed or changed. |

For example, retain ESLint, Prettier, and Jest and adapt their script paths instead of installing
Vite+. Existing CI and hooks are integrations too; reuse their checks rather than duplicating them.

## 4/5 — Review and confirm

Show the Git plan, proposed moves, affected paths and scripts, tooling decisions, and lockfile changes.
Include any proposed frontend source-to-destination moves, alias changes, and routes to verify in the
same approval. Preserve the current router and URLs by default.
Apply [bootstrap skill selection](bootstrap.md#skill-selection-during-bootstrap) to affected work.
Show resolved skill paths, missing coverage, and the exact paths for `AGENTS.md` and `.gitignore`.
If optional copies resolved, confirm in the approval prompt which ones the user has reviewed and wants to use.
Identify conflicts explicitly: for example, keeping npm and adopting the EV pnpm workspace are incompatible.
If a retained tool needs path changes or a monorepo root placement exception, explain the minimum
adaptation or narrower scope here. Record any approved exceptions in the project docs. Preserve
existing CI status names unless the plan includes coordinating required-check changes. Ask once to
approve the resolved plan. If a conflict still requires a decision, stop instead of guessing.

## 5/5 — Migrate and verify

After confirmation, check that required and selected skill paths still resolve. Load applicable EV
guidance and only unchanged, confirmed optional copies before writing. Prepare [Git](git.md) and record
baseline build, test, and applicable lint/type/format results before editing. Inspect commands and
isolate outputs and services when needed. If a baseline cannot run, record why and avoid claiming
equivalence. Stop before moving paths with unresolved conflicts or overlapping changes; keep user changes intact.

Apply the approved moves in place. Update affected workspace manifests, imports and aliases,
framework paths, environment file locations, scripts, hooks, CI, and deployment references. Preserve
working versions where possible, existing tests, secret handling, and database migration history.
For approved frontend layout changes, apply the local [frontend guide](frontend-structure.md#apply-and-verify)
and compare affected route behavior with the baseline, including direct navigation where applicable.
With an approved package-manager switch, verify a frozen install using the new lockfile before
removing the old one. Reuse retained verification commands in the new layout; follow the
[tooling reference](tooling.md) for approved additions or adaptations.

Add missing project/backlog docs and merge setup decisions into existing docs. For approved OpenSpec,
follow [bootstrap integration guidance](bootstrap.md) without rerunning a starter
generator. Apply [wiring](setup.md) and its helper check. Rerun equivalent checks and smoke-test the
moved apps; report regressions separately from baseline failures. On a rerun, compare the current
setup with recorded choices first. If the plan is satisfied, report it as current without prompting,
or editing.
