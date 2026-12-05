# Repository guidance

- For every request in this repository, make edits directly in this checkout. Never create or use a
  sibling `my-skills-worktrees` worktree unless the user explicitly requests one. This repository
  instruction overrides skill workflows that would otherwise default to a worktree.
- Put each maintained skill in `skills/<skill-name>/SKILL.md`.
- Keep the directory name and the skill's frontmatter `name` aligned; use lowercase kebab-case.
- Prefix every maintained skill name and directory with `ev-`.
- Make each skill's description state when it should activate and what it does.
- Keep instructions concise. Put skill-specific templates in `assets/` and supporting material in `references/` under that skill.
- Add third-party skills to `CATALOG.md` with their upstream source and install command; do not copy their files into `skills/`.
- Before publishing, verify the Skills CLI can list the repository's skills.

## Maintained setup skills

- `skills/ev-project-setup/SKILL.md` — guided bootstrap, migration, and portable `AGENTS.md` skill wiring.

## Maintained implementation skills

- `skills/ev-coding-standards/SKILL.md` — installed pre-coding rule selection and check/fix/update workflows.
- `skills/ev-api-contracts/SKILL.md` — first-party JSON response contracts, optimistic locking, pagination decision gate, and validated extensible cursors.
- `skills/ev-postgres/SKILL.md` — PostgreSQL timestamp precision, locking, and transaction rules.
- `skills/ev-dead-code/SKILL.md` — find and safely remove proven-unused code.
- `skills/ev-code-simplification/SKILL.md` — find duplication and simplify code without changing behavior.

## Maintained coding rule skills

- `skills/ev-code-rules/SKILL.md` — general/frontend/backend coding rules.
- `skills/ev-typescript-rules/SKILL.md` — optional TypeScript contract rules.
- `skills/ev-react-rules/SKILL.md` — optional React component, hook, and rendering rules.
- `skills/ev-nextjs-rules/SKILL.md` — optional Next.js route and client/server boundary rules.
- `skills/ev-nestjs-rules/SKILL.md` — optional NestJS plural grouping, DTO/global validation, optimistic locking, API/docs setup, health contracts, injected-service naming, and test ownership rules.

Technology companions apply before implementation through `ev-coding-standards` and extend
`ev-code-rules`; they do not initiate separate reviews or delegate. Maintained skills
run in one agent thread: do not spawn subagents or parallel reviewers; perform applicable checks
sequentially.

## Manual rule maintenance

- Edit the existing rule owner and align affected examples, contracts, tests, and documentation.
- Preserve exceptions and unrelated work; run affected tests, metadata/link validation, and Skills CLI discovery.
- Repository setup/update helpers are explicit maintenance tools, not prerequisites for installed skill use.
- Do not create contribution branches/worktrees, publish, or change global configuration unless requested.

<!-- ev-project-skills:start -->
## Skill activation

At the start of every session, inspect the harness's available skill names and descriptions.
If unavailable or incomplete, inspect `SKILL.md` metadata in the project's `.agents/skills/`,
`.opencode/skills/`, and `.claude/skills/`, then the equivalent user locations, including
`~/.agents/skills/` and `~/.config/opencode/skills/`. Use any project registry only after checking
that its entries still resolve. Prefer project-local copies of the same skill and report shadowing
or incompatible sources; do not silently mix versions.

Resolve references relative to each selected installed skill. Normal skill use must not search for,
clone, or require the upstream repository or its Git state. Use installed paths and available skill
metadata for provenance; unavailable source revisions do not block work.

Before loading skill bodies, resolve the current task's intended changes from the request and relevant
context. Select guidance for that scope, not every skill associated with the repository or earlier
tasks. If the intended changes are ambiguous, clarify before editing.
For prose-only documentation, skill instructions, or other non-code edits, load matching task guidance
without unrelated coding rules. Select by changed behavior and contracts, not file extension alone:
executable examples, runtime configuration, schemas, and API contracts may need coding/domain rules.
For mixed work, load rules for affected responsibilities; reselect when scope expands.

Select installed guidance on demand in two ways:

- **Rules:** Before the first affected edit, use the planned files, owning package, and actual
  behavior or technology to load the rules that govern the change. Repeat before editing newly
  affected scope, including code, executable examples, configuration, and shared contracts.
- **Task workflows:** Match the requested activity to skill descriptions. Load matching workflows
  before acting, even when unnamed. Do not bootstrap, review, or clean up a project just because a
  skill is installed or an ordinary edit touches related files.

Load each matching `SKILL.md` and its required references; reuse unchanged full guidance already in
context. Discover newly installed skills, but do not limit selection to a fixed list or treat
discovery as loading. If `docs/backlog/README.md` defines the project's backlog workflow, follow it
when planning or closing backlog work, including any linked OpenSpec change.

Apply compatible instructions from all applicable skills together without requiring third-party skills.
Follow the instruction hierarchy and applicable project guidance; do not treat skill origin as priority.
For irreconcilable instructions with no governing priority, identify the sources and affected action,
surface the conflict, and obtain a decision before that action. Do not silently weaken EV rules.

Before generating or changing code, load `ev-coding-standards`. Follow its pre-coding workflow to
read complete general, applicable frontend/backend, technology, and implementation rules. Reuse
`ev-code-rules` rules while generating code; do not defer standards until an explicit review.
Apply standards as coding guidance and run relevant project checks, including affected integration.
Do not automatically review work units, assess every rule after implementation, keep review-evidence
ledgers, or reconcile review coverage at handoff. Reuse check results only while they cover the completed
state. Before compaction retain task/check context; afterward verify current changes and reload missing
full rules. Retain installed rule paths, available skill metadata, and performed checks in task context.
Use the normal concise completion response to report changes, relevant checks/results, unresolved blockers,
required decisions, and material verification gaps. Detailed standards reports belong to explicit check/fix
requests; honor user requests for rule sources or verification details. For explicit standards checks/fixes, report every finding with severity, location, rule, evidence,
impact, minimal fix, and fixed/remaining status when applicable. Use other skills for functional reviews.

Use the skill tool when available; otherwise read the resolved local `SKILL.md` directly and follow
its references. If a required core skill or required reference is missing, name the exact gap and
resolve it before affected edits. A technology with no maintained companion is a coverage gap:
apply available core rules without inventing technology rules or claiming full coverage.

Preserve the instruction hierarchy, applicable nested project guidance, skill exceptions, and plan
mode. Surface unresolved policy conflicts before affected changes. Keep maintained EV workflows
in the current agent thread; never spawn subagents or parallel reviewers. A skill match does not
authorize installation, unrelated edits, commits, publication, or destructive operations.
<!-- ev-project-skills:end -->
