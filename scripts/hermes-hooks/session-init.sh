#!/usr/bin/env bash
#
# ⚑⚑⚑ SUPERSEDED by D-072 (2026-05-20) ⚑⚑⚑
#
# This Bash script was the WRONG SHAPE for Hermes Agent v0.14+.
# Hermes uses Python plugin callbacks (`ctx.register_hook(...)`),
# NOT Bash hook scripts at named paths.
#
# REPLACED BY:
#   vault/scripts/hermes-plugins/dyrne_vault/__init__.py
#     → on_session_start_handler() + pre_llm_call_inject_doctrine()
#
# Per GC-002 no-deletion: this file is preserved as audit-trail of
# the original (wrong) integration assumption. DO NOT execute or
# deploy. See MIGRATION-LOG D-072 + Hermes docs:
#   https://hermes-agent.nousresearch.com/docs/user-guide/features/hooks
#   https://hermes-agent.nousresearch.com/docs/guides/build-a-hermes-plugin
#
# ⚑⚑⚑ END SUPERSEDED BANNER ⚑⚑⚑
#
# Original content below (PRESERVED FOR AUDIT — NOT FOR DEPLOYMENT):
#
# session-init.sh
# Hermes session-init hook — fires on session-start.
# Auto-injects the always-on doctrine layer into the agent context.
#
# Ratified per D-059 (Phase 5 v2 plan-gate, 2026-05-20):
# - Option B Layered Native architecture
# - Hermes-native memory-layer extension (D-057 axis 1)
# - 4 D-048 memory-seed gaps as developmental priors
#
# Governing: GC-001, GC-002, D-022 canonisation-gate, D-044, D-057.
#
# Usage: invoked by Hermes runtime at session start, before first
#   tool call. Outputs to stdout; Hermes reads and injects.
#
# Failure mode: if any required file is missing, abort with an error
#   to stderr and exit non-zero. Hermes will not start the session
#   on init failure — fail-loud is the right behaviour for a body-
#   critical hook.

set -euo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"
LOG_FILE="${DYRNE_HOOK_LOG:-/var/log/dyrne/session-init.log}"

log() {
  echo "[$(date -Iseconds)] session-init: $*" >> "$LOG_FILE"
}

require_file() {
  local f="$1"
  if [[ ! -r "$f" ]]; then
    log "ERROR: required file missing or unreadable: $f"
    echo "session-init: ERROR — required file missing: $f" >&2
    exit 1
  fi
}

log "session-init invoked"

# 1. AGENTS.md — vault orientation (always-loaded)
AGENTS="${VAULT_ROOT}/AGENTS.md"
require_file "$AGENTS"

# 2. doctrine/index.md — always-on canonical index
DOCTRINE_INDEX="${VAULT_ROOT}/doctrine/index.md"
require_file "$DOCTRINE_INDEX"

# 3. The 4 D-048 memory-seed-gap developmental priors
PRIOR_SESSION="${VAULT_ROOT}/doctrine/seed-priors/dyrne-session-workflow.md"
PRIOR_VAULT="${VAULT_ROOT}/doctrine/seed-priors/dyrne-vault-and-persistence.md"
PRIOR_HOST="${VAULT_ROOT}/doctrine/seed-priors/host-comms-prefs.md"
PRIOR_PERSON="${VAULT_ROOT}/doctrine/seed-priors/dyrne-personality-development.md"
PRIOR_D044="${VAULT_ROOT}/doctrine/seed-priors/D-044-WHAT-SHE-IS.md"
PRIOR_D057="${VAULT_ROOT}/doctrine/seed-priors/PHASE-5-DIRECTION.md"
PRIOR_SEED="${VAULT_ROOT}/doctrine/seed-priors/THE-SEED.md"

for f in "$PRIOR_SESSION" "$PRIOR_VAULT" "$PRIOR_HOST" \
         "$PRIOR_PERSON" "$PRIOR_D044" "$PRIOR_D057" "$PRIOR_SEED"; do
  require_file "$f"
done

# Emit the always-on stack. Hermes consumes from stdout.
emit_section() {
  local label="$1"
  local file="$2"
  echo
  echo "=== ${label} (source: ${file#$VAULT_ROOT/}) ==="
  echo
  cat "$file"
  echo
}

emit_section "VAULT ORIENTATION" "$AGENTS"
emit_section "GOVERNING DOCTRINE — D-044 CANONICAL" "$PRIOR_D044"
emit_section "GOVERNING DOCTRINE — THE-SEED (GC-001)" "$PRIOR_SEED"
emit_section "GOVERNING DOCTRINE — PHASE-5 DIRECTION" "$PRIOR_D057"
emit_section "DOCTRINE INDEX" "$DOCTRINE_INDEX"
emit_section "DEVELOPMENTAL PRIOR — session-workflow" "$PRIOR_SESSION"
emit_section "DEVELOPMENTAL PRIOR — vault-and-persistence" "$PRIOR_VAULT"
emit_section "DEVELOPMENTAL PRIOR — host-comms-prefs" "$PRIOR_HOST"
emit_section "DEVELOPMENTAL PRIOR — personality-development (RESERVED)" "$PRIOR_PERSON"

# Optional: emit prior session state if continuing a thread
SESSION_ID="${HERMES_SESSION_ID:-}"
PREV_STATE="${VAULT_ROOT}/_agent/state/${SESSION_ID}-prev.md"
if [[ -n "$SESSION_ID" && -r "$PREV_STATE" ]]; then
  emit_section "PRIOR SESSION STATE" "$PREV_STATE"
fi

log "session-init complete; emitted always-on stack"
exit 0
