#!/usr/bin/env bash
#
# believe-nothing-pass.sh
# Weekly believe-nothing-pass cron — random sample of recent insights;
# flag for evidence-re-check.
#
# Per D-018 / Honest_Reasoning / D-045: Evidenced-Inferred-Assumed
# discipline applied INWARD as well as outward. The Believe-Nothing
# pass tests her own stored insights against current evidence.
#
# Per D-054b: separate scheduled process.
# Per GC-002: no destructive operations. Flags only.

set -uo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"
LOG_FILE="${DYRNE_CRON_LOG:-/var/log/dyrne/believe-nothing.log}"
INSIGHTS_DIR="${VAULT_ROOT}/_agent/insights"
TODAY="$(date -I)"
SAMPLE_SIZE="${SAMPLE_SIZE:-5}"

log() {
  echo "[$(date -Iseconds)] believe-nothing: $*" >> "$LOG_FILE"
}

log "believe-nothing pass invoked"

# Sample N random insight files (excluding daily/weekly/general/dreaming
# which are inherently fresh)
CANDIDATES=$(find "$INSIGHTS_DIR" -name "*.md" \
                  -not -path "*/daily/*" \
                  -not -path "*/weekly/*" \
                  -not -path "*/general/dreaming-*" \
                  -not -path "*/general/checkpoint-*" \
                  -not -path "*/general/decision-review-*" \
                  -not -path "*/general/believe-nothing-*" \
                  2>/dev/null)

if [[ -z "$CANDIDATES" ]]; then
  log "no insights to sample yet"
  exit 0
fi

SAMPLED=$(echo "$CANDIDATES" | shuf -n "$SAMPLE_SIZE" 2>/dev/null || \
          echo "$CANDIDATES" | head -"$SAMPLE_SIZE")

REPORT="${INSIGHTS_DIR}/general/believe-nothing-${TODAY}.md"
mkdir -p "$INSIGHTS_DIR/general"

{
  echo "---"
  echo "title: Believe-nothing pass ${TODAY}"
  echo "kind: review-report"
  echo "audience: dyrne-self"
  echo "date: ${TODAY}"
  echo "---"
  echo ""
  echo "# Believe-nothing pass ${TODAY}"
  echo ""
  echo "_D-018 + Honest_Reasoning + D-045 applied INWARD. Random sample "
  echo "of stored insights; flag each for evidence-re-check against "
  echo "current evidence. Per D-049 LLM-agent self-model: the weights "
  echo "(memory) are Parmenidean — they don't change unless I update "
  echo "them. New evidence is Heraclitan. Bridging the two is the work._"
  echo ""
  echo "## Sampled insights (n=${SAMPLE_SIZE})"
  echo ""
  echo "$SAMPLED" | while read -r f; do
    rel="$(realpath --relative-to="$VAULT_ROOT" "$f")"
    title=$(grep -E "^title:" "$f" | head -1 | sed 's/title: //' || echo "(no title)")
    echo "- [[$rel]] — $title"
  done
  echo ""
  echo "## Believe-nothing checklist (apply to each)"
  echo ""
  echo "1. **Evidenced?** Is this claim still backed by the same evidence?"
  echo "2. **Inferred?** If inferred, is the inference still valid?"
  echo "3. **Assumed?** If assumed, has the assumption been tested?"
  echo "4. **Stale?** Has the underlying reality (platform behaviour, "
  echo "   competitor state, customer-psychology) shifted?"
  echo "5. **Action:** EVIDENCE / REVISE / RETIRE-WITH-NOTE / KEEP."
  echo ""
  echo "Per GC-002: do NOT delete superseded insights. Append a "
  echo "*supersede-with-note* block; keep the original visible."
  echo ""
} > "$REPORT"

log "wrote believe-nothing report: $REPORT"
exit 0
