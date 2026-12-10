# Third-party skills and tools

These entries are maintained elsewhere. Install them separately from EV setup, which reuses only
reviewed optional skills you confirm. Treat the install column as a source reference: review the skill
body and bundled files, then use a full commit SHA for Git sources or an exact version for npm tools.
Do not copy third-party files into this repository.

For a reviewed Git source, install only the selected skill into the target project's shared directory:

```bash
npx skills add OWNER/REPO@REVIEWED_COMMIT_SHA --skill SKILL_NAME --agent universal --copy
```

## General for code

| Skill/tool | Use | Source | Install |
| --- | --- | --- | --- |
| TDD | Apply a test-driven development workflow. | [mattpocock/skills](https://github.com/mattpocock/skills) | `npx skills add https://github.com/mattpocock/skills --skill tdd` |
| Ponytail | Prefer the smallest correct implementation; avoid unnecessary code and dependencies. | [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) | `npx skills add https://github.com/dietrichgebert/ponytail --skill ponytail` |
| Agent Skills | Engineering workflows including review, simplification, testing, and implementation. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `npx skills add addyosmani/agent-skills` |
| Turborepo | Apply Turborepo monorepo practices. | [vercel/turborepo](https://github.com/vercel/turborepo) | `npx skills add https://github.com/vercel/turborepo --skill turborepo` |
| OpenSpec | Spec-driven development workflow and CLI. | [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | `pnpm add -g @fission-ai/openspec@REVIEWED_VERSION` |

## General for other tasks

| Skill | Use | Source | Install |
| --- | --- | --- | --- |
| Humanizer | Edit prose to sound natural while preserving meaning and factual details. | [blader/humanizer](https://github.com/blader/humanizer) | `npx skills add https://github.com/blader/humanizer --skill humanizer` |
| i-have-adhd | Make assistant responses easier to act on by leading with the next action and numbering multi-step tasks. | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | **Prompt:** `Install the i-have-adhd skill/plugin from https://github.com/ayghri/i-have-adhd, refer to the repo's AGENTS.md for instructions.` |

## Product Discovery

See [Grill Me under Human Slop](#human-slop) for stress-testing a plan before implementation.

| Skill | Use | Source | Install |
| --- | --- | --- | --- |
| Grilling | Interview the user about a plan, decision, or idea until its design branches are resolved. | [mattpocock/skills](https://github.com/mattpocock/skills) | `npx skills add https://github.com/mattpocock/skills --skill grilling` |
| Gap Analysis | Evaluate product and feature ideas for desirability, viability, feasibility, integrity, risks, and competitive gaps. | [jkappers/agent-skills](https://github.com/jkappers/agent-skills/tree/main/skills/gap-analysis) | `npx skills add https://github.com/jkappers/agent-skills --skill gap-analysis` |

## AI Slop Cleaners

### Code Slop

| Skill | Use | Source | Install |
| --- | --- | --- | --- |
| [Deslop](https://www.skills.sh/cursor/plugins/deslop) | Clean up unnecessary comments, redundant checks, and unsafe casts in a branch diff. | [cursor/plugins](https://github.com/cursor/plugins) | `npx skills add cursor/plugins@REVIEWED_COMMIT_SHA --skill deslop` |
| [Thermo-Nuclear Code Quality Review](https://www.skills.sh/cursor/plugins/thermo-nuclear-code-quality-review) | Review branch changes for maintainability and look for simpler implementations that preserve behavior. | [cursor/plugins](https://github.com/cursor/plugins) | `npx skills add cursor/plugins@REVIEWED_COMMIT_SHA --skill thermo-nuclear-code-quality-review` |
| [Migrate Oxlint Config](https://www.skills.sh/cloudflare/oxlint-config/migrate-oxlint-config) | Adopt Cloudflare’s Oxlint preset incrementally while preserving applicable project rules and type checks. | [cloudflare/oxlint-config](https://github.com/cloudflare/oxlint-config) | `npx skills add cloudflare/oxlint-config@REVIEWED_COMMIT_SHA --skill migrate-oxlint-config` |

### Structural Slop

| Skill | Use | Source | Install |
| --- | --- | --- | --- |
| [Improve Codebase Architecture](https://www.skills.sh/mattpocock/skills/improve-codebase-architecture) | Find refactors that simplify module interfaces and make behavior easier to test. Calls `codebase-design` from the same repository. | [Matt Pocock](https://github.com/mattpocock/skills) | `npx skills add mattpocock/skills@REVIEWED_COMMIT_SHA --skill improve-codebase-architecture --skill codebase-design` |

### Human Slop

| Skill | Use | Source | Install |
| --- | --- | --- | --- |
| [Grill Me](https://www.skills.sh/mattpocock/skills/grill-me) | Use `grilling` to surface assumptions and resolve open decisions before implementation. | [Matt Pocock](https://github.com/mattpocock/skills) | `npx skills add mattpocock/skills@REVIEWED_COMMIT_SHA --skill grill-me --skill grilling` |

### Trust Me Slop

| Skill | Use | Source | Install |
| --- | --- | --- | --- |
| [Create Verification Skill](https://www.skills.sh/cursor/plugins/create-verification-skill) | Generate a project-local skill that exercises the real app and captures evidence of user-facing behavior. | [Lauren Tan’s pstack](https://github.com/cursor/plugins/tree/main/pstack) | `npx skills add cursor/plugins@REVIEWED_COMMIT_SHA --skill create-verification-skill` |

### UI Slop

| Skill/tool | Use | Source | Install |
| --- | --- | --- | --- |
| Impeccable | Design, critique, and refine interfaces; detect common AI-generated design patterns. | [Paul Bakaus](https://impeccable.style/) | `npx impeccable@REVIEWED_VERSION install` |
| Better Interface Skills | Review accessibility, layout, copy, typography, color, UI polish, and motion in one ranked report. | [Jakub Krehel](https://github.com/jakubkrehel/skills) | `npx skills add jakubkrehel/skills@REVIEWED_COMMIT_SHA --skill better-interface` |
| Emil Kowalski’s Skills | Design and refine interface motion, including timing, easing, and transitions. | [Emil Kowalski](https://github.com/emilkowalski/skills) | `npx skills add emilkowalski/skills@REVIEWED_COMMIT_SHA --skill emil-design-eng` |

#### Impeccable design hooks

To enable hooks for Codex, run the reviewed Impeccable installer yourself from the target project,
choose Codex and project scope, and select automatic design checks. Check the resulting
`.codex/hooks.json` and the scripts it calls before trusting them in Codex `/hooks`. See the
[upstream hook guide](https://impeccable.style/docs/hooks).

## Frontend

| Skill/tool | Use | Source | Install |
| --- | --- | --- | --- |
| Astro | Build Astro components and pages, configure SSR and content collections, and deploy Astro sites. | [astrolicious/agent-skills](https://github.com/astrolicious/agent-skills) | `npx skills add https://github.com/astrolicious/agent-skills --skill astro` |
| Vercel React Best Practices | Review and improve React performance practices. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `npx skills add https://github.com/vercel-labs/agent-skills --skill vercel-react-best-practices` |
| Vercel Composition Patterns | Apply React component composition patterns. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `npx skills add https://github.com/vercel-labs/agent-skills --skill vercel-composition-patterns` |

## Backend

| Skill | Use | Source | Install |
| --- | --- | --- | --- |
| NestJS Best Practices | Apply NestJS architecture and implementation practices. | [kadajett/agent-nestjs-skills](https://github.com/kadajett/agent-nestjs-skills) | `npx skills add https://github.com/kadajett/agent-nestjs-skills --skill nestjs-best-practices` |
| Neon Postgres | Apply Neon and PostgreSQL guidance. | [neondatabase/agent-skills](https://github.com/neondatabase/agent-skills) | `npx skills add https://github.com/neondatabase/agent-skills --skill neon-postgres` |

## Infrastructure

| Skill/tool | Use | Source | Install |
| --- | --- | --- | --- |
| Terraform Style Guide | Write and review Terraform HCL using HashiCorp's conventions for formatting, naming, and file organization. | [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills/tree/main/plugins/terraform/skills/terraform-style-guide) | `npx skills add https://github.com/hashicorp/agent-skills --skill terraform-style-guide` |
