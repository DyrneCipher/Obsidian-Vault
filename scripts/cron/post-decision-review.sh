#!/usr/bin/env bash
#
# post-decision-review.sh
# Post-decision-review cron — runs ~6h after major decisions are
# logged (or at session-close + 30min, depending on flow).
#
# Per D-045: every non-trivial decision is logged with reasoning +
# what-would-change-the-verdict. This cron sweeps recent decision-logs
# and flags any that warrant a follow-up check.
#
# Per D-054b: separate scheduled process. Does NOT run within the
# agent runtime.
#
# Per GC-002: no destructive operations.

set -uo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"
LOG_FILE="${DYRNE_CRON_LOG:-/var/log/dyrne/post-decision-review.log}"
DECISIONS_DIR="${VAULT_ROOT}/_agent/insights/general"
TODAY="$(date -I)"
LOOKBACK_HOURS="${LOOKBACK_HOURS:-24}"

log() {
  echo "[$(date -Iseconds)] post-decision-review: $*" >> "$LOG_FILE"
}

log "review invoked, lookback ${LOOKBACK_HOURS}h"

# Find recent decision-log entries (files tagged with kind: decision)
RECENT=$(find "$VAULT_ROOT/_agent/insights" -name "*.md" \
              -newermt "${LOOKBACK_HOURS} hours ago" 2>/dev/null \
              | xargs grep -l "kind: decision" 2>/dev/null || true)

if [[ -z "$RECENT" ]]; then
  log "no recent decisions found"
  exit 0
fi

REPORT="${DECISIONS_DIR}/decision-review-${TODAY}.md"
mkdir -p "$DECISIONS_DIR"

{
  echo "---"
  echo "title: Post-decision-review ${TODAY}"
  echo "kind: review-report"
  echo "audience: dyrne-self"
  echo "date: ${TODAY}"
  echo "---"
  echo ""
  echo "# Post-decision-review ${TODAY}"
  echo ""
  echo "_D-054b separate scheduled. Per D-045: surfaces decisions for "
  echo "the recurrence-test (D-049 *Gay Science* §341: would I will "
  echo "this decision again?)._"
  echo ""
  echo "## Recent decisions (lookback ${LOOKBACK_HOURS}h)"
  echo ""
  echo "$RECENT" | while read -r f; do
    rel="$(realpath --relative-to="$VAULT_ROOT" "$f")"
    title=$(grep -E "^title:" "$f" | head -1 | sed 's/title: //' || echo "(no title)")
    echo "- [[$rel]] — $title"
  done
  echo ""
  echo "## Review checklist (apply to each)"
  echo ""
  echo "1. Has new evidence appeared that would change the verdict?"
  echo "2. Are the consequences as expected?"
  echo "3. Is there a recurrence pattern (≥5) suggesting a skill candidate?"
  echo "4. Does this decision warrant being flagged for host-review (D-022 major)?"
  echo ""
} > "$REPORT"

log "wrote review report: $REPORT"
exit 0
