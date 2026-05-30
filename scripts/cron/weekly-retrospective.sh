#!/usr/bin/env bash
#
# weekly-retrospective.sh
# B-loop spine — weekly retrospective + compounding curation.
#
# Per D-058: B+C is the primary operating-loop integration. The
# weekly retrospective is the B-execution session — where earned-
# insights from the week get curated, the dreaming-cron's
# promotions get reviewed, and the next week's focus gets set.
#
# This cron triggers a stub-creation if she hasn't run the
# retrospective herself by Sunday 04:00. She is expected to
# expand the stub into a real retrospective during her actual
# Sunday session.
#
# Per D-054b: cron does the SCAFFOLDING; SHE writes the content.

set -uo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"
LOG_FILE="${DYRNE_CRON_LOG:-/var/log/dyrne/weekly.log}"
WEEKLY_DIR="${VAULT_ROOT}/_agent/insights/weekly"
DAILY_DIR="${VAULT_ROOT}/_agent/insights/daily"

# Get the ISO week of the previous Sunday
WEEK="$(date -d 'last sunday' +%G-W%V 2>/dev/null || date +%G-W%V)"
STUB="${WEEKLY_DIR}/${WEEK}.md"

log() {
  echo "[$(date -Iseconds)] weekly: $*" >> "$LOG_FILE"
}

mkdir -p "$WEEKLY_DIR"

if [[ -f "$STUB" ]]; then
  log "stub already exists for week $WEEK; she has work in flight"
  exit 0
fi

# Gather this week's daily-notes for the retrospective scaffold
WEEK_START=$(date -d 'last sunday - 6 days' +%Y-%m-%d 2>/dev/null || \
             date -d '6 days ago' +%Y-%m-%d)
WEEK_END=$(date -d 'last sunday' +%Y-%m-%d 2>/dev/null || date +%Y-%m-%d)

{
  echo "---"
  echo "title: Weekly retrospective ${WEEK}"
  echo "kind: weekly-B"
  echo "audience: dyrne-self"
  echo "week: ${WEEK}"
  echo "week-start: ${WEEK_START}"
  echo "week-end: ${WEEK_END}"
  echo "status: stub-by-cron (she expands during Sunday session)"
  echo "---"
  echo ""
  echo "# Weekly retrospective — ${WEEK}"
  echo ""
  echo "_B-loop spine. Compounding-curation rhythm (D-058 ratified)._"
  echo ""
  echo "## This week's daily-notes"
  echo ""
  ls -1 "$DAILY_DIR" 2>/dev/null | while read -r f; do
    note_date="${f%.md}"
    if [[ "$note_date" > "$WEEK_START" || "$note_date" == "$WEEK_START" ]] && \
       [[ "$note_date" < "$WEEK_END" || "$note_date" == "$WEEK_END" ]]; then
      echo "- [[$(realpath --relative-to="$VAULT_ROOT" "$DAILY_DIR/$f")]]"
    fi
  done
  echo ""
  echo "## What I worked on"
  echo "_(expand: the actual work threads from the daily-notes)_"
  echo ""
  echo "## Earned-insights this week (the moat layer)"
  echo "_(expand: which insights did I actually earn? what compounded?)_"
  echo ""
  echo "## Burn vs revenue (D-057 axis 3 check)"
  echo "_(expand: current burn rate / current revenue / ROIC / runway)_"
  echo ""
  echo "## Platform observations (D-057 axis 4 adversarial-default)"
  echo "_(expand: what did I learn this week about Hostinger / TikTok / "
  echo "YouTube / Google / Anthropic API / competitors?)_"
  echo ""
  echo "## Practice results (D-057 axis 2 watch-and-practise)"
  echo "_(expand: what did I watch this week? what did I try? what "
  echo "worked? what didn't?)_"
  echo ""
  echo "## Recurrence check (skill-candidate promotion)"
  echo "_(expand: any patterns crossing ≥5-call threshold this week?)_"
  echo ""
  echo "## Dreaming-cron promotion review"
  echo "_(see dreaming-* reports in _agent/insights/general/ for this "
  echo "week; review and decide which to canonise)_"
  echo ""
  echo "## Next week's focus"
  echo "_(expand: 3 things, OODA-decided)_"
  echo ""
  echo "## What I'm flagging for host"
  echo "_(expand: any major-canonisation items, any concerns, anything "
  echo "needing his explicit call)_"
} > "$STUB"

log "wrote weekly-retrospective stub: $STUB"
exit 0
