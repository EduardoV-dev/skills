---
name: ev-product-qa
description: "Trigger: product QA for an OpenSpec spec or change, a diff, or app modules. Plan and run Playwright checks for user-facing requirements, regressions, and edge cases."
license: Apache-2.0
metadata:
  author: "eduardovdev"
  version: "1.0"
---

# EV Product QA

Use **Plan** to draft test cases and **Run** to execute an approved plan. Default to Plan when the
request does not name a mode. Drafting a plan does not authorize running it.

Test observable product behavior: whether features meet requirements, withstand edge cases, and
work when users take paths the spec did not anticipate. Use the app's normal UI with Playwright.
Code, database internals, and infrastructure are outside QA scope. Use specs, diffs, and existing
tests to inform coverage; verify outcomes through the product.

## Artifacts

Store `qa-plan.md`, `qa-results.md`, and evidence under `.qa/<scope>/` at the target repository root.
Use the OpenSpec change ID as the scope for a single change; otherwise use a short, stable scope name.
Reuse the approved plan on subsequent runs and keep any custom artifact paths inside `.qa/`.

Before saving in a Git repository, ensure the root `.gitignore` excludes `/.qa/`. Preserve existing
entries, avoid duplicate rules, and verify the intended paths are ignored. If artifacts are already
tracked, flag that before writing; an ignore rule alone does not untrack them. In a read-only agent,
draft the Markdown in chat and defer saving to an authorized writable agent.

## Plan

1. Define scope. For a small change, cover the named scenarios and nearby regressions. For modules,
   map the workflows, roles, state changes, and interactions with other modules. Record required
   behavior the browser cannot verify.
2. Read the relevant OpenSpec requirements and scenarios, including updated and still-applicable
   requirements. Use available diffs and tests to identify regression risks. If the diff is
   unavailable, use the material provided and record the limitation. Flag spec gaps and conflicts
   with observed behavior. Without a spec, cite the source of each expectation and mark assumptions
   for review.
3. Draft `qa-plan.md` with scope, sources, environment, setup, test data, and coverage gaps. Give
   each case a stable ID, source or business rule, preconditions, steps, and an observable expected
   result. Identify cases that need unavailable data, tools, or product decisions.
4. Group cases into **Baseline** and **Exploration**. Baseline covers required happy paths,
   validation errors, and known edge cases. Exploration covers unexpected sequences such as duplicate
   clicks, refreshes mid-flow, interrupted saves, or concurrent edits in two tabs. Prioritize by
   user impact and name the rule each probe should preserve: for example, a stock transfer retry
   must preserve the total stock across both locations.

## Run

1. Read the approved plan and confirm the build, browser, and local or test environment. Reuse the
   project's Playwright setup and its `verify-<app>` skill when available. Use disposable data and
   a separate browser context where possible. If prerequisites are missing, mark affected cases
   **Blocked** and continue with independent cases. Flag outdated expectations for review before
   changing assertions.
2. Exercise any in-scope record operation the product supports, including creating, reading,
   listing, updating, deleting, and restoring. Use disposable records or fixtures designated for
   the round when changing or deleting data. Track identifiers and current state for all records
   created during the round, including those the app creates as side effects. Record dependencies
   that could affect cleanup.
3. Run the baseline first. Check observable outcomes, including state after reload or downstream
   effects when relevant. A success message alone does not prove a save persisted. Start exploration
   only when every required baseline check passes; otherwise mark exploration **Not run** and
   explain why. Assign new IDs to useful follow-up probes. Capture screenshots, traces, or relevant
   logs when available, keeping credentials and sensitive test data out of the evidence.
4. Write `qa-results.md` with the plan path, tested revision, environment, browser, and coverage
   gaps. For each case, report its ID, status (**Passed**, **Failed**, **Blocked**, or **Not run**),
   and what happened. For failures, include expected and actual behavior, reproduction steps,
   evidence, user impact, and a recommended fix. Label suspected causes as hypotheses and report
   spec gaps separately from confirmed bugs.
5. At the end of each round, including rounds that stop early, if the round created data, summarize
   what remains and ask: **Remove all data created in this round, or keep it all?** Wait for the
   answer. If cleanup is approved, use supported app operations to remove the round's records,
   verify the result through the app, and report anything that could not be removed. Record the
   cleanup choice and outcome in `qa-results.md`.

If asked to fix findings, treat implementation as a separate task. Add a repeatable product-level
regression check for each confirmed bug, then rerun the affected cases and the baseline for the
agreed scope.

## Example requests

- `@ev-product-qa Plan QA for the OpenSpec change add-inventory-transfers.`
- `@ev-product-qa Plan QA for the inventory and supplier management modules.`
- `@ev-product-qa Run the approved .qa/add-inventory-transfers/qa-plan.md with Playwright.`
