# dyrne-vault — general Hermes plugin

*Companion to `dyrne-vault-memory` MemoryProvider. Handles always-
on doctrine injection + D-022 canonisation-gate enforcement +
vault-aware slash commands. Per Hermes Agent v0.14+.*

## Why two plugins (memory + general)?

Hermes' MemoryProvider ABC has the constraint *"Only one external
memory provider can be active simultaneously."* So `dyrne-vault-
memory` claims that slot for the semantic-retrieval layer. This
plugin handles everything ELSE that's not memory-provider-shaped:

- **Always-on doctrine injection** (first turn of every session)
- **Slash commands** (`/vault-status`, `/canonise-skill`, `/grill`)
- **D-022 canonisation-gate enforcement** (blocks writes to
  `doctrine/` without explicit promotion)

## Hooks

| Hook | Purpose |
|---|---|
| `on_session_start` | Pre-warm always-on layer cache |
| `pre_llm_call` | Inject AGENTS.md + doctrine/index.md + seed-priors on first turn |
| `on_session_end` | Clear session cache; log |
| `pre_tool_call` | Block writes to `doctrine/` per D-022 (returns `action: block`) |

## Slash commands

- **`/vault-status`** — show vault file counts + state summary
- **`/canonise-skill <name>`** — surface candidate + show shell
  command for canonisation-gate promotion (the actual bash script
  at `scripts/init/promote-skill-candidate.sh` is the host-
  consult gate)
- **`/grill <topic>`** — open grill-with-docs interview session per
  D-067 voice-authoring methodology + D-071 DDD substrate

## Installation

Place at `~/.hermes/plugins/dyrne_vault/` on the Hostinger VPS.
Either symlink from vault source-of-truth or copy at container
init via Docker setup.

Enable:

```bash
hermes plugins enable dyrne-vault
```

This plugin is ADDITIVE — it works alongside whatever memory
provider is active. For her, that's `dyrne-vault-memory` per
D-059.

## Constraints honoured

- **D-022 canonisation-gate** — `pre_tool_call` blocks `write_file`
  / `patch` operations targeting `doctrine/` paths at runtime;
  guides her to `_agent/drafts/` + canonisation pipeline
- **GC-002 no-deletion** — never deletes anything
- **D-057 axis 1** — extends Hermes via plugin surface; does not
  run as a sidecar
- **D-067 voice-authoring** — `/grill` skill surfaces the
  methodology; the actual style-guide-authoring is HERS post-
  Phase-7
- **First-turn-only injection** — relies on Hermes' prompt cache
  for subsequent turns; avoids token-waste from re-injecting
  doctrine on every turn

## Hermes documentation references

- https://hermes-agent.nousresearch.com/docs/user-guide/features/hooks
- https://hermes-agent.nousresearch.com/docs/guides/build-a-hermes-plugin
- https://hermes-agent.nousresearch.com/docs/reference/slash-commands
