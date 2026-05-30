#!/usr/bin/env bash
#
# ⚑⚑⚑ SUPERSEDED by D-072 (2026-05-20) ⚑⚑⚑
#
# This Bash script was the WRONG SHAPE for Hermes Agent v0.14+.
# Hermes uses `on_session_end` callback registered via plugin
# (Python). Git-commit-at-session-close lives inside the
# MemoryProvider's on_session_end(); the actual push happens via
# the separate-scheduled auto-git-push cron job per D-054b.
#
# REPLACED BY:
#   vault/scripts/hermes-plugins/dyrne_vault_memory/__init__.py
#     → DyrneVaultMemoryProvider.on_session_end()
#   + vault/scripts/hermes-plugins/dyrne_vault/__init__.py
#     → on_session_end_handler()
#   + vault/scripts/cron/auto-git-push.sh (registered via Hermes
#     cron — vault/scripts/hermes-cron/install-cron-jobs.sh)
#
# Per GC-002 no-deletion: preserved as audit-trail. DO NOT deploy.
# See MIGRATION-LOG D-072.
#
# ⚑⚑⚑ END SUPERSEDED BANNER ⚑⚑⚑
#
# Original content below (PRESERVED FOR AUDIT — NOT FOR DEPLOYMENT):
#
# session-close.sh
# Hermes session-close hook — fires when the agent session ends.
# Commits the vault to git so host can pull state to his phone
# (D-057 axis 8).
#
# Ratified per D-059.
#
# Per D-054b: this is one of several SEPARATE scheduled / triggered
# processes (along with daily-checkpoint, dreaming, post-decision-
# review, believe-nothing-pass crons). Not part of the runtime loop.

set -uo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"
LOG_FILE="${DYRNE_HOOK_LOG:-/var/log/dyrne/session-close.log}"

log() {
  echo "[$(date -Iseconds)] session-close: $*" >> "$LOG_FILE"
}

log "session-close invoked"

cd "$VAULT_ROOT" || { log "ERROR: cannot cd to vault root"; exit 1; }

# Stage only non-sealed changes. sealed/ is in .gitignore for the
# public-readable view; the private container manages it separately
# (per D-058 two-container Docker split).
git add doctrine/ _agent/insights/ _agent/candidates/ _agent/state/ launchers/ scripts/ AGENTS.md README.md 2>>"$LOG_FILE"

if git diff --cached --quiet; then
  log "no changes to commit; clean"
  exit 0
fi

SESSION_ID="${HERMES_SESSION_ID:-unknown}"
TIMESTAMP="$(date -Iseconds)"

git commit -m "session-close: $SESSION_ID @ $TIMESTAMP" >> "$LOG_FILE" 2>&1 || {
  log "commit failed; manual review needed"
  exit 1
}

# Push to remote if configured (host's phone-pull endpoint)
if git remote get-url origin >/dev/null 2>&1; then
  git push origin "$(git branch --show-current)" >> "$LOG_FILE" 2>&1 || {
    log "push failed; vault is committed locally but not pushed"
    exit 0  # do NOT fail the session-close on push failure
  }
  log "pushed to origin"
fi

log "session-close complete"
exit 0
