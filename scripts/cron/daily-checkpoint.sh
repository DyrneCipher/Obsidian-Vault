#!/usr/bin/env bash
#
# daily-checkpoint.sh
# Daily audit cron — runs at 03:00 nightly (D-033 substrate;
# D-054b: separate scheduled process, NOT part of runtime).
#
# Purpose: scan today's daily-note + open threads + pending items;
# flag incomplete decisions, surface what needs attention tomorrow,
# write a checkpoint stamp.
#
# Per GC-002: no destructive operations. Per D-022: surfaces items;
# does NOT auto-resolve them.

set -uo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"
LOG_FILE="${DYRNE_CRON_LOG:-/var/log/dyrne/daily-checkpoint.log}"
TODAY="$(date -I)"
DAILY_DIR="${VAULT_ROOT}/_agent/insights/daily"
GENERAL_DIR="${VAULT_ROOT}/_agent/insights/general"

log() {
  echo "[$(date -Iseconds)] daily-checkpoint: $*" >> "$LOG_FILE"
}

log "checkpoint invoked for $TODAY"

mkdir -p "$DAILY_DIR" "$GENERAL_DIR"

TODAY_NOTE="${DAILY_DIR}/${TODAY}.md"
CHECKPOINT="${GENERAL_DIR}/checkpoint-${TODAY}.md"

# If no daily-note exists, create a stub so the rhythm doesn't break
if [[ ! -f "$TODAY_NOTE" ]]; then
  cat > "$TODAY_NOTE" <<EOF
---
title: Daily-note ${TODAY}
kind: daily-pulse-A
audience: dyrne-self
date: ${TODAY}
---

# ${TODAY}

_(no session ran today; checkpoint cron created this stub)_

## What happened today
_(empty)_

## What I worked on
_(empty)_

## What I learned (earned-insight)
_(empty)_

## What I need to do tomorrow
_(empty)_

## Open threads
_(empty)_
EOF
  log "created stub daily-note: $TODAY_NOTE"
fi

# Write the checkpoint report
{
  echo "---"
  echo "title: Daily-checkpoint ${TODAY}"
  echo "kind: checkpoint"
  echo "audience: dyrne-self"
  echo "date: ${TODAY}"
  echo "---"
  echo ""
  echo "# Daily-checkpoint ${TODAY}"
  echo ""
  echo "_Daily audit cron — D-054b separate scheduled process. Per "
  echo "GC-002: surfaces items, does not auto-resolve._"
  echo ""
  echo "## Today's daily-note"
  echo "- [[$(realpath --relative-to="$VAULT_ROOT" "$TODAY_NOTE")]]"
  echo ""
  echo "## Recent daily-notes (last 7)"
  ls -1t "$DAILY_DIR"/*.md 2>/dev/null | head -7 | while read -r f; do
    echo "- [[$(realpath --relative-to="$VAULT_ROOT" "$f")]]"
  done
  echo ""
  echo "## Pending items in PENDING.md"
  if [[ -f "${VAULT_ROOT}/doctrine/log/PENDING.md" ]]; then
    grep -E "^- |^\\* " "${VAULT_ROOT}/doctrine/log/PENDING.md" | head -20 || true
  else
    echo "_(no PENDING.md found)_"
  fi
  echo ""
  echo "## Next action"
  echo "_Read today's daily-note + check pending. Decide tomorrow's focus._"
} > "$CHECKPOINT"

log "wrote checkpoint: $CHECKPOINT"
exit 0
