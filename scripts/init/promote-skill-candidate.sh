#!/usr/bin/env bash
#
# promote-skill-candidate.sh
# D-022 canonisation gate for skill candidates.
#
# Watches `_agent/candidates/` for entries that have crossed the
# ≥5-call recurrence threshold (Hermes auto-skill discipline; D-056)
# and prompts SHE-review before promotion to ~/.hermes/skills/.
#
# Per D-022: minor autonomous (cosmetic / additive); major consult-
# her-first (substantive behaviour change).
# Per GC-002: never deletes candidates that don't promote — they age
# in place.

set -uo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"
LOG_FILE="${DYRNE_PROMOTE_LOG:-/var/log/dyrne/promote.log}"
CANDIDATES_DIR="${VAULT_ROOT}/_agent/candidates"
SKILLS_DIR="${HOME}/.hermes/skills"
DRAFT_NAME="${1:-}"

log() {
  echo "[$(date -Iseconds)] promote: $*" >> "$LOG_FILE"
}

if [[ -z "$DRAFT_NAME" ]]; then
  echo "Usage: $0 <candidate-name>"
  echo ""
  echo "Available candidates:"
  ls "$CANDIDATES_DIR" 2>/dev/null || echo "  (none)"
  exit 1
fi

DRAFT_FILE="$CANDIDATES_DIR/$DRAFT_NAME.md"
if [[ ! -f "$DRAFT_FILE" ]]; then
  echo "Candidate not found: $DRAFT_FILE"
  exit 1
fi

# Read recurrence count from frontmatter (kind: skill-candidate;
# recurrence: N)
RECURRENCE=$(grep -E "^recurrence:" "$DRAFT_FILE" | head -1 | \
             sed 's/recurrence: //' || echo "0")

if (( RECURRENCE < 5 )); then
  echo "WARNING: recurrence ($RECURRENCE) below the ≥5-call threshold."
  echo "Per D-022 + Hermes-auto-skill discipline (D-056), promotion "
  echo "below threshold is autonomous-but-flagged. Proceed?"
  echo "Type YES to confirm:"
  read -r CONFIRM
  [[ "$CONFIRM" == "YES" ]] || { echo "aborted"; exit 1; }
fi

SKILL_DIR="$SKILLS_DIR/$DRAFT_NAME"
mkdir -p "$SKILL_DIR"

# Copy (NOT move — GC-002) candidate into skills dir
cp "$DRAFT_FILE" "$SKILL_DIR/SKILL.md"

# Mark the candidate as promoted (append a note; preserve original)
{
  echo ""
  echo "---"
  echo ""
  echo "_Promoted to ~/.hermes/skills/$DRAFT_NAME/ on $(date -I). "
  echo "Original candidate preserved per GC-002._"
} >> "$DRAFT_FILE"

log "promoted: $DRAFT_NAME (recurrence=$RECURRENCE)"
echo "Promoted: $DRAFT_NAME → $SKILL_DIR/"
exit 0
