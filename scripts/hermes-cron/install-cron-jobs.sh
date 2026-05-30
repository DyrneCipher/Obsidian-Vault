#!/usr/bin/env bash
#
# install-cron-jobs.sh — register the D-054b separate-scheduled audit
# processes with Hermes' native cron scheduler.
#
# Per Hermes Agent v0.14+ cron architecture:
#   - Jobs stored at ~/.hermes/cron/jobs.json (atomic write)
#   - Register via `hermes cron add ...`
#   - no_agent=True mode runs scripts directly + delivers stdout
#     without invoking the LLM (perfect for audit jobs that don't
#     need reasoning — saves tokens + skips runtime entanglement)
#
# Hermes docs:
#   https://hermes-agent.nousresearch.com/docs/user-guide/features/cron
#   https://hermes-agent.nousresearch.com/docs/developer-guide/cron-internals
#
# Ratified per D-072 (Hermes-integration verification). Replaces the
# Linux crontab.dyrne approach with Hermes-native cron — better
# integration (skip_if_session_active, skip_memory, native delivery).

set -euo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"

# ───── DAILY AUDIT (A-loop sub-rhythm + D-054b separate-scheduled) ──

# 03:00 nightly — D-033 canonical timing
hermes cron add \
    --name "daily-checkpoint" \
    --schedule "0 3 * * *" \
    --no-agent \
    --script "${VAULT_ROOT}/scripts/cron/daily-checkpoint.sh" \
    --description "D-033 canonical daily-checkpoint cron; scans daily-note + pending"

# 03:15 nightly — dreaming-cron (D-054b)
hermes cron add \
    --name "dreaming" \
    --schedule "15 3 * * *" \
    --no-agent \
    --script "${VAULT_ROOT}/scripts/cron/dreaming.py" \
    --description "D-054b dreaming-cron; promote recurring patterns in daily/"

# ───── PER-SESSION AUDIT (post-decision review) ──────────────────────

# Every 6 hours — post-decision-review (D-054b)
hermes cron add \
    --name "post-decision-review" \
    --schedule "0 */6 * * *" \
    --no-agent \
    --script "${VAULT_ROOT}/scripts/cron/post-decision-review.sh" \
    --description "D-054b post-decision-review; sweep recent decision-logs"

# ───── WEEKLY (B-loop spine + D-054b) ────────────────────────────────

# Sunday 04:00 — weekly retrospective (B-loop spine per D-058)
hermes cron add \
    --name "weekly-retrospective" \
    --schedule "0 4 * * 0" \
    --no-agent \
    --script "${VAULT_ROOT}/scripts/cron/weekly-retrospective.sh" \
    --description "D-058 B-loop weekly retrospective stub-creation"

# Sunday 04:30 — believe-nothing-pass (D-054b)
hermes cron add \
    --name "believe-nothing-pass" \
    --schedule "30 4 * * 0" \
    --no-agent \
    --script "${VAULT_ROOT}/scripts/cron/believe-nothing-pass.sh" \
    --description "D-054b believe-nothing weekly sweep; sample insights for re-check"

# ───── INDEX MAINTENANCE ─────────────────────────────────────────────

# Monday 05:00 — full vault reindex (catch drift between markdown +
# vector index)
hermes cron add \
    --name "reindex-vault" \
    --schedule "0 5 * * 1" \
    --no-agent \
    --script "${VAULT_ROOT}/scripts/init/reindex.py --vault ${VAULT_ROOT}" \
    --description "Weekly full ChromaDB reindex from markdown"

# ───── GIT-PUSH (D-057 axis 8 host-phone-readability) ─────────────

# Every 30 minutes — auto-commit + push for host's phone-pull
hermes cron add \
    --name "auto-git-push" \
    --schedule "*/30 * * * *" \
    --no-agent \
    --script "${VAULT_ROOT}/scripts/cron/auto-git-push.sh" \
    --description "D-057 axis 8 phone-readability sync; every 30 min"

# ───── DONE ──────────────────────────────────────────────────────────

echo "Hermes cron jobs registered. Verify with: hermes cron list"
echo ""
echo "Note: this script assumes 'hermes' CLI is on PATH (installed via"
echo "       pip install hermes-agent or the relevant install path)."
echo ""
echo "To unregister: hermes cron remove <name>"
echo "To list:       hermes cron list"
echo "To trigger:    hermes cron run <name>  (manual fire for testing)"
