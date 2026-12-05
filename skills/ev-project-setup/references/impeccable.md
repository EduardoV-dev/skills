# Install Impeccable with Codex Design Hooks

For UI projects, enable Codex design hooks by default. Show the shared Impeccable skill path and
the `.codex/hooks.json` exception in stage 4; apply the approved plan in stage 5. Do not run a
second per-agent installer.

- From the confirmed project root, use
  `npx --yes impeccable install -y --providers=codex --scope=project`. The `codex` provider puts
  the skill in `.agents/skills/impeccable/`; `.codex/hooks.json` is the only allowed agent-specific
  write. Verify those destinations for the installed version before running it in the target.
- If hooks are declined, reuse a readable shared project or global skill. If the skill is missing,
  add `--no-hooks` to the command. When hooks are approved and reference the project-local
  launcher, install the shared project copy if missing so the hooks can run even with a global copy.
- On a rerun, check for Impeccable's `PostToolUse` and `Stop` handlers in `.codex/hooks.json` and
  inspect the effective hook status using the installed skill's documented status command. If hooks
  are missing after a previous `--no-hooks` install, use the same project command only if it can
  preserve the existing skill. Reuse working hooks. Preserve unrelated handlers, explicit opt-outs,
  and malformed files. Do not use `--force`; report conflicts.
- Report the configured handlers and any remaining Codex trust requirement. Ask the user to review
  and trust the hooks in `/hooks` after setup. Never change Codex's trust records or claim the hooks
  ran based only on their presence in the project.
