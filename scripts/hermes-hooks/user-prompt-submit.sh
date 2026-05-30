#!/usr/bin/env bash
#
# ⚑⚑⚑ SUPERSEDED by D-072 (2026-05-20) ⚑⚑⚑
#
# This Bash script was the WRONG SHAPE for Hermes Agent v0.14+.
# Hermes' equivalent hook is `pre_llm_call` registered via plugin
# callback (Python), NOT a Bash script at a named path. The
# semantic-retrieval-on-every-turn is handled by the MemoryProvider
# ABC's prefetch() method, NOT by a hook script.
#
# REPLACED BY:
#   vault/scripts/hermes-plugins/dyrne_vault_memory/__init__.py
#     → DyrneVaultMemoryProvider.prefetch()
#
# Per GC-002 no-deletion: preserved as audit-trail. DO NOT deploy.
# See MIGRATION-LOG D-072 + Hermes docs:
#   https://hermes-agent.nousresearch.com/docs/developer-guide/memory-provider-plugin/
#
# ⚑⚑⚑ END SUPERSEDED BANNER ⚑⚑⚑
#
# Original content below (PRESERVED FOR AUDIT — NOT FOR DEPLOYMENT):
#
# user-prompt-submit.sh
# Hermes user-prompt-submit hook — fires on each agent turn before
# the model receives the prompt. Auto-injects top-K semantic matches
# from the vector index (Level-3 mem-search pattern; D-059 Option B
# Layered Native ratification).
#
# Ratified per D-059. Sized to the 4 GB hybrid-Ollama box (D-036).
#
# Usage: invoked by Hermes runtime at each agent turn.
#   stdin = the prompt the user just submitted
#   stdout = additional context to inject (top-K matches as markdown)
#
# Failure mode: log + emit nothing + exit 0 (do NOT block the turn
#   if retrieval fails — the user gets the agent without semantic
#   injection rather than no agent at all).

set -uo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"
LOG_FILE="${DYRNE_HOOK_LOG:-/var/log/dyrne/user-prompt-submit.log}"
INDEX_DIR="${VAULT_ROOT}/_agent/.index"
RETRIEVE_SCRIPT="${VAULT_ROOT}/scripts/ingest/retrieve.py"
K="${DYRNE_RETRIEVE_K:-5}"

log() {
  echo "[$(date -Iseconds)] user-prompt-submit: $*" >> "$LOG_FILE"
}

PROMPT="$(cat)"

if [[ -z "$PROMPT" ]]; then
  log "empty prompt; skipping retrieval"
  exit 0
fi

if [[ ! -d "$INDEX_DIR" ]]; then
  log "index not initialised; skipping retrieval (run scripts/init/reindex.sh)"
  exit 0
fi

if [[ ! -x "$RETRIEVE_SCRIPT" ]]; then
  log "retrieve.py missing or not executable; skipping retrieval"
  exit 0
fi

# Call retrieve.py with the prompt; it returns top-K matches as
# markdown sections with source-attribution headers.
RESULT=$(echo "$PROMPT" | "$RETRIEVE_SCRIPT" --k "$K" --index "$INDEX_DIR" 2>>"$LOG_FILE" || true)

if [[ -z "$RESULT" ]]; then
  log "no matches returned (empty or error)"
  exit 0
fi

# Emit matches. Hermes injects to context.
cat <<EOF
=== SEMANTIC MATCHES (top-$K from vault) ===

$RESULT

=== END SEMANTIC MATCHES ===

EOF

log "injected top-$K matches"
exit 0
