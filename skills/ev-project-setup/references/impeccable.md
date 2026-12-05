# Install Impeccable with Codex Design Hooks

For UI projects, enable the Codex design hooks by default. Include the Codex project install and
hook setup in stage 4; apply it in stage 5 without adding another interview question. If the
chosen agent is not Codex, install missing Impeccable skills there as well; use
`--providers=<provider-id> --no-hooks` for a separate non-Codex install so only Codex gets hooks.
Run the Codex install **first** so the non-Codex command does not suppress its hook setup.

- For a fresh Codex install, run `npx --yes impeccable install -y --providers=codex --scope=project`
  from the confirmed project root. Omit `--no-hooks` unless explicitly requested.
- On a rerun, check for Impeccable's `PostToolUse` and `Stop` handlers in `.codex/hooks.json` and
  inspect the effective hook status using the installed skill's documented status command. If hooks
  are missing after a previous `--no-hooks` install, run the same Codex-scoped install command;
  it adds missing hooks without replacing the existing skill. Reuse working hooks. Preserve
  unrelated handlers, explicit opt-outs, and malformed files. Do not use `--force`; report conflicts.
- Report the configured handlers and any remaining Codex trust requirement. Ask the user to review
  and trust the hooks in `/hooks` after setup. Never change Codex's trust records or claim the hooks
  ran based only on their presence in the project.
