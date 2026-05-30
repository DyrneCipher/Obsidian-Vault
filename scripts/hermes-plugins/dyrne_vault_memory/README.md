# dyrne-vault-memory — Hermes MemoryProvider plugin

*Per Hermes Agent v0.14+ plugin architecture. Implements the
MemoryProvider ABC. Ratified at D-059 + D-072 (boundary-substrate
Hermes-integration verification).*

## What it does

- **`prefetch(query)`** — embeds the user query via local Ollama
  (`nomic-embed-text-v1.5` by default), retrieves top-K matches from
  ChromaDB over the vault, returns them as injected context. Hermes
  joins this into the user message preserving prompt cache.
- **`sync_turn(user, assistant)`** — appends the turn to today's
  `_agent/insights/daily/<date>.md` per D-058 A-loop. Background
  thread; non-blocking.
- **`on_session_end(messages)`** — writes session-state file +
  commits the vault locally. (Push is handled by separate `auto-git-
  push` cron job per D-054b separate-scheduled.)
- **`on_pre_compress(messages)`** — placeholder for D-057 axis 5
  moat-preservation across context compression.
- **`shutdown()`** — clean exit.

## Installation

Place this directory at `~/.hermes/plugins/dyrne_vault_memory/` on the
Hostinger VPS. Either symlink from the vault source-of-truth or copy
at container init via the Docker setup.

Enable:

```bash
hermes plugins enable dyrne-vault-memory
```

Then set the memory provider in `~/.hermes/config.yaml`:

```yaml
memory:
  provider: dyrne-vault
```

## Configuration

| Env var | Default | Purpose |
|---|---|---|
| `DYRNE_VAULT_ROOT` | `/opt/dyrne/vault` | Vault root path |
| `DYRNE_EMBEDDING_MODEL` | `nomic-embed-text-v1.5` | Ollama embedding model |
| `OLLAMA_HOST` | `http://localhost:11434` | Ollama endpoint |
| `DYRNE_RETRIEVE_K` | `5` | Number of top matches to inject |

Or interactively via Hermes' `/config` setup wizard — `get_config_
schema()` exposes the fields.

## Index population

The plugin queries ChromaDB but does NOT build the index. Initial
population + periodic rebuild happens via the cron job in
`~/.hermes/cron/reindex/` (calls `scripts/init/reindex.py`).

## Constraints honoured

- **D-022 canonisation-gate** — writes go to `_agent/insights/`
  only; never to `doctrine/`
- **GC-002 no-deletion** — `sync_turn` is append-only; daily-notes
  grow, never shrink
- **D-054b separate-scheduled audit** — `prefetch`/`sync_turn` run
  inside the turn loop; audit work (dreaming/believe-nothing-pass/
  post-decision-review/git-push) runs as separate Hermes cron jobs
- **D-057 axis 1** — extends Hermes' OWN memory subsystem via the
  MemoryProvider ABC; does not run as a sidecar
- **D-057 axis 5** — earned-insights at `_agent/insights/` compound
  via semantic retrieval over time
- **D-057 axis 8** — `on_session_end` commits the vault so the host's
  phone pull always reflects current state

## Hermes documentation references

- https://hermes-agent.nousresearch.com/docs/developer-guide/memory-provider-plugin/
- https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers
- https://hermes-agent.nousresearch.com/docs/user-guide/features/hooks
