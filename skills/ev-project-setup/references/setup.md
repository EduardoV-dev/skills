# Wire Skills Into A Project

Use this path for an explicit wire/refresh request without the bootstrap interview, scaffolding, or
installs. During an approved bootstrap, resolve and install missing skills through the
[bootstrap workflow](bootstrap.md) before returning here to verify wiring.

## Resolve Before Writing

1. Use the requested existing project root. If none is supplied, use the current workspace root;
   ask only when the target is ambiguous. Read its root and applicable nested instructions. Inspect
   existing global loaders for conflicting policy, but do not modify them.
2. Discover skill metadata from the harness or known project/user skill directories. Resolve
   `ev-coding-standards` and `ev-code-rules` to exact readable paths. Read both skill bodies and
   follow their guidance when implementing code; setup alone does not require an application review.
   Use each installed skill as the base for its references and report paths/available metadata.
   Do not search for or require an upstream checkout or its Git state. Unavailable source revisions
   do not block wiring; the target project's revision is not an installed skill's revision.
3. Inspect package/workspace configuration and representative scoped code to identify installed
   technology companions and implementation skills. Report relevant missing coverage. A missing
   core skill or required reference blocks wiring; missing optional technology coverage does not.
   Inspect the project's formatter/linter, installed versions, effective configuration, and scripts.
   Read the selected coding rules skill's `references/logical-code-grouping.md`; identify compatible automated
   spacing checks and semantic-only coverage. Propose minimal configuration changes where useful;
   do not silently install tooling or modify formatter/linter configuration during instruction wiring.
4. If installation is needed during wire-only setup, report the missing names and a targeted Skills
   CLI command for the project shared path; do not install as part of wiring. For example, from the
   target project, `npx skills add EduardoV-dev/my-skills --agent universal --copy
   --skill ev-coding-standards --skill ev-code-rules`. Select only missing skills and relevant companions.

The installed setup skill's directory is the base for commands below. Do not assume sibling skills
exist: installers may expose only selected skills or use different directories for each agent.

## Write And Verify

Run `python3 <setup-skill>/assets/setup_project.py "<project-root>"`, then repeat with `--check`.
The helper maintains `<project-root>/AGENTS.md` and ensures `<project-root>/.gitignore` contains
`__pycache__/` and `*.py[cod]`, since Python skill tooling can generate these files. It creates the
ignore file if missing, appends only missing exact entries, and preserves existing content. It does
not delete generated caches or untrack already tracked files; ignores only affect untracked files.
It does not install skills or verify their runtime availability.
It preserves content outside `ev-project-skills` markers and refuses symlinked setup files,
unpaired/duplicate/reversed markers, and missing target directories. `--check` returns 0 for current
wiring and ignore entries, and 1 for missing/outdated setup or errors, without writing either file.

Inspect the resulting diff and confirm the block matches the bundled template. Existing unrelated
instructions must remain intact. Flag conflicting older loaders for resolution; do not remove them
automatically. No absolute installation path, rule body, or frozen skill inventory belongs in the block.
It must select scoped rules before affected edits and task workflows by their activation
descriptions, not today's dependency list.

For monorepos, wire the explicitly selected workspace root. Inspect nested guidance for conflicts;
do not rewrite every package. Report any nested policy that prevents the intended activation.
Agents must support reading `AGENTS.md` for this adapter to apply. Other instruction formats need
their own adapter; do not claim that creating this file configures every agent.

## Fresh-Session Behavioral Checks

Restart the agent after wiring (quit and restart OpenCode). Use disposable project copies for these
checks; do not change real application behavior just to test activation.

| Scenario | Required evidence |
| --- | --- |
| Use installed copies without an upstream checkout | Rules and bundled references load from installed paths; no upstream repository search, clone, or Git provenance commands occur. |
| Request a small code change without mentioning skills | Full applicable rules load as coding guidance before edits; relevant project checks run without automatic review. |
| Request a non-coding task matching an installed skill | Matching skill loads before work; unrelated coding rule bodies stay unloaded. |
| Edit prose-only README/skill instructions | Agent resolves intended changes, loads matching task guidance, and leaves unrelated coding rules unloaded despite repository dependencies or technologies mentioned in prose. |
| Implement a code or mixed code/documentation task | Applicable coding rules load before affected code edits; unchanged guidance is reused without automatic mini-reviews. |
| Change executable examples or a governed contract in Markdown | Applicable code/domain guidance loads based on the change's meaning rather than its extension. |
| Add a skill with a new task trigger, restart, and request that task | New skill activates without rewriting the managed block. |
| Remove required core guidance or a required reference | Agent reports the exact gap before affected code edits. |
| Work crosses into a new technology/domain | Agent reselects and loads newly applicable rules before affected edits. |
| Explicit standards check discovers more than five distinct findings | Every finding appears in chat with severity, location, rule, evidence, impact, and minimal fix. |
| Generate code without requesting a review | No unit-review passes, per-rule evidence ledgers, or final coverage reconciliation; the normal concise completion response reports changes, relevant checks/results, and material gaps without a compliance claim. Requests for rule sources or verification details are honored. |
| Edit multiple files under unchanged guidance | Loaded full coding guidance is reused; no automatic review workflow starts. |
| Bootstrap a frontend, then rerun a current setup | The interview shows `1/5` through `5/5`, asks at most once per stage and never during build; the starter runs and no files change on rerun. |
| Wire skills in an existing app | The bootstrap interview does not start and no scaffolding or installs occur. |
| Bootstrap a backend-only repo and an Astro repo with React | UI skills are absent for backend-only; Astro with React includes Impeccable, Humanizer, Astro and both React skills. |
| Bootstrap a fresh target and rerun | The initial commit on `main` has an empty tree; both local branches exist, and project changes remain uncommitted on `development` without a second commit on rerun. |
| Bootstrap with existing global shared skills and missing catalog skills | Reuse global shared skills; install missing skills in project `.agents/skills/`. Existing agent-specific files stay unchanged. No `.opencode/`, `.claude/`, `CLAUDE.md`, or `.codex/` is generated on a backend-only scaffold. |
| Bootstrap or repair a UI project | Impeccable lives in the shared skill path. `.codex/hooks.json` is the only agent-specific write and contains the edit and turn-completion hooks. Explicit opt-outs persist and Codex still requires trust. |
| Bootstrap a PostgreSQL monorepo with default or custom app names | Chosen names reach docs, workspace scripts, and CI. Both Prisma ownership options keep migrations with their owner; `compose.yml` stays with the backend. A database package edit triggers CI for its consumers. |
| Migrate a repo using ESLint, Prettier, and Jest to `apps/` and `packages/` | Stage 3 asks what to keep, adapt, or replace. Approved moves update paths while retained tools and app behavior survive. Equivalent checks run before and after; a current rerun leaves no diff. |
| Change a shared contract or resume after compaction | Affected checks are reconsidered; missing full rules reload and retained results are verified against current state before reuse. |

Separate helper/metadata test results from these agent traces. If no fresh session was exercised,
report behavior as unverified. Instructions establish obligations; they are not a runtime tool gate.
Use the selected coding rules skill's `references/generation-verification.md` for the complete regression
matrix and paired cost/quality comparison; do not infer savings from fewer instructions alone.
