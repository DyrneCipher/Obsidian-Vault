#!/usr/bin/env bash
#
# auto-git-push.sh
# Periodic auto-commit + push for host's phone-readability
# (D-057 axis 8). Runs every 30 min via cron.
#
# Per GC-002: NEVER deletes; only commits + pushes.
# Per D-054b: separate scheduled process.

set -uo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"
LOG_FILE="${DYRNE_CRON_LOG:-/var/log/dyrne/auto-git-push.log}"

log() {
  echo "[$(date -Iseconds)] auto-git-push: $*" >> "$LOG_FILE"
}

cd "$VAULT_ROOT" || { log "ERROR: cannot cd to vault"; exit 1; }

# Only commit non-sealed paths (sealed/ is gitignored or in private
# container only)
git add doctrine/ _agent/insights/ _agent/candidates/ _agent/state/ \
        launchers/ AGENTS.md README.md 2>>"$LOG_FILE"

if git diff --cached --quiet; then
  exit 0  # no changes; quiet exit
fi

git commit -m "auto-push @ $(date -Iseconds)" >> "$LOG_FILE" 2>&1 || {
  log "commit failed"
  exit 0  # do not fail the cron on commit failure
}

# Push if remote configured. host's phone-pull endpoint.
if git remote get-url origin >/dev/null 2>&1; then
  git push origin "$(git branch --show-current)" >> "$LOG_FILE" 2>&1 || {
    log "push failed (network? auth?); local commit OK"
  }
fi

log "auto-push complete"
exit 0
