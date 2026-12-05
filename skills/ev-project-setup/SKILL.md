---
name: ev-project-setup
description: "Trigger: bootstrap a repository, migrate an existing project, wire or refresh skills. Build a starter or adopt the EV layout and tooling."
license: Apache-2.0
metadata:
  author: "eduardovdev"
  version: "1.5"
---

# EV Project Setup

## Activation Contract

Use for an explicit repository bootstrap, migration to EV conventions, setup repair, or skill wiring
request. Do not run during ordinary implementation, review, or routine session startup.

## Hard Rules

- Use the explicit target root. Preserve existing apps, choices, instructions, and unrelated changes;
  never silently migrate layout or replace configs. A current setup leaves no diff on rerun.
- Keep project instructions in `AGENTS.md`. Reuse shared skills from project `.agents/skills/` and
  `~/.agents/skills/`; install missing approved skills only in the project's `.agents/skills/`.
  Do not generate agent-specific files, including `.opencode/`, `.claude/`, `CLAUDE.md`, and
  `.codex/`. Leave existing agent-specific files untouched. The only exception is `.codex/hooks.json`
  for [Impeccable's design hooks](references/impeccable.md). This applies to starters and installers
  as well as direct edits.
- Bootstrap and migration have exactly five visible numbered stages and at most four prompts.
  Ask one stage at a time and wait; report known choices without asking again. Stage 5 never prompts.
- In plan mode inspect and plan only. Use the stage 4 confirmation for installs, writes, and the
  [Git plan](references/git.md). Leave project changes uncommitted on `development`; only the
  empty root commit for a repo without history is allowed. Do not publish or install globally.

## Decision Gates

| Situation | Action |
| --- | --- |
| New project | Follow [bootstrap](references/bootstrap.md) to build and verify the chosen starter. |
| Existing project asked to adopt the EV structure | Follow [migration](references/migration.md). Keep detected tooling by default; ask what to keep, adapt, or replace. |
| Repair requested | Inspect first; reuse known choices and their stage numbers. Fill only confirmed gaps. |
| Wire or refresh installed skills only | Follow [wiring](references/setup.md); skip the interview, installs, and scaffolding. |
| Conflict, missing required guidance, or unsupported installer | Preserve existing files; report the exact blocker or coverage gap. |

## Execution Steps

1. **1/5 — Repository layout:** Confirm monorepo or standalone. Monorepos use Turborepo + pnpm with
   `apps/` and `packages/`; standalone apps and tooling live at the root. For migration, show proposed moves.
2. **2/5 — Application stack:** Ask for the app type and stack, optional monorepo app names, and
   [Prisma ownership](references/database.md) when applicable. Preserve the detected stack on migration.
3. **3/5 — Development tooling:** Ask once about tooling, integrations, and
   [starter packages](references/dependencies.md). React Compiler (React + Vite and Next.js) and
   Scalar API docs are required for applicable new apps. For migration, show the detected tools
   and ask the user to keep, adapt, or replace them.
4. **4/5 — Review and confirm:** Show the resolved plan, including branch changes, paths, tooling,
   app dependencies, shared skill installs and Codex design hooks for UI projects. Ask once for approval.
5. **5/5 — Build and verify** (new) or **5/5 — Migrate and verify** (existing): Apply the approved
   plan on `development`, wire skills, and verify the apps run. Use the wiring helper and its `--check`.

## Output Contract

Report the target, start commands, selected skills and tooling, checks run, and remaining blockers.
For migration, also report the moves, tooling kept or changed, and results compared with the baseline.
For wire-only requests also report the wiring path, changed/unchanged state, and missing coverage.
Distinguish fresh-session behavior from file checks; restart the agent to reload changed instructions.

## References

- [Bootstrap stages and catalog installs](references/bootstrap.md)
- [Migrate an existing project](references/migration.md)
- [Prepare local Git branches](references/git.md)
- [Project wiring and behavioral checks](references/setup.md)
- [Managed project instructions](assets/project-instructions.md)
- [Project wiring helper](assets/setup_project.py)
