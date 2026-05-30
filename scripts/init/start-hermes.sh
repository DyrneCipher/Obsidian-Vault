#!/usr/bin/env bash
#
# start-hermes.sh — Container CMD for hermes-private (REWRITTEN
# 2026-05-20 per D-072 Hermes-integration verification).
#
# Per D-059 ratified architecture + D-072 corrections:
#   - Hermes uses ~/.hermes/ for config + plugins + cron + skills
#     (NOT custom INI / Bash hook directories)
#   - Plugins are Python packages at ~/.hermes/plugins/<name>/
#   - Cron is Hermes-native at ~/.hermes/cron/jobs.json (registered
#     via `hermes cron add`), NOT Linux crontab
#   - Config is YAML at ~/.hermes/config.yaml
#
# Boot sequence:
#   1. Verify vault integrity
#   2. Install vault-sourced config + plugins to ~/.hermes/ if not
#      already deployed (symlinks; vault remains source-of-truth)
#   3. Build initial vector index if first-boot
#   4. Register Hermes-native cron jobs if not already registered
#   5. Boot Hermes runtime

set -euo pipefail

VAULT_ROOT="${DYRNE_VAULT_ROOT:-/opt/dyrne/vault}"
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
LOG_DIR="/var/log/dyrne"

mkdir -p "$LOG_DIR" "$HERMES_HOME"

# ──── 1. Verify the vault is intact ──────────────────────────────────

if [[ ! -f "$VAULT_ROOT/AGENTS.md" ]]; then
  echo "FATAL: vault not found or AGENTS.md missing at $VAULT_ROOT" >&2
  exit 1
fi

# ──── 2. Install vault-sourced config + plugins to ~/.hermes/ ────────
#
# Vault is source-of-truth. ~/.hermes/ has symlinks back to vault so
# updates in git propagate to runtime without redeployment.

# Config
if [[ ! -f "$HERMES_HOME/config.yaml" ]]; then
  ln -sfn "$VAULT_ROOT/scripts/hermes-config/config.yaml" "$HERMES_HOME/config.yaml"
  echo "config.yaml symlinked from vault"
fi

# Plugins
mkdir -p "$HERMES_HOME/plugins"
for plugin in "$VAULT_ROOT/scripts/hermes-plugins/"*/; do
  plugin_name="$(basename "$plugin")"
  target="$HERMES_HOME/plugins/$plugin_name"
  if [[ ! -e "$target" ]]; then
    ln -sfn "$plugin" "$target"
    echo "plugin $plugin_name symlinked from vault"
  fi
done

# ──── 3. First-boot index population ─────────────────────────────────

if [[ ! -d "$VAULT_ROOT/_agent/.index/chroma" ]]; then
  echo "First-boot: building initial vector index..."
  python3 "$VAULT_ROOT/scripts/init/reindex.py" --vault "$VAULT_ROOT" --verbose
fi

# ──── 4. Register Hermes-native cron jobs if not yet registered ──────

if [[ ! -f "$HERMES_HOME/cron/jobs.json" ]] || \
   ! grep -q "dreaming" "$HERMES_HOME/cron/jobs.json" 2>/dev/null; then
  echo "Registering Hermes-native cron jobs..."
  bash "$VAULT_ROOT/scripts/hermes-cron/install-cron-jobs.sh" || \
    echo "WARNING: cron registration failed; verify 'hermes' CLI is on PATH"
fi

# ──── 5. Enable plugins (Hermes requires explicit enable) ────────────

hermes plugins enable dyrne-vault 2>/dev/null || true
hermes plugins enable dyrne-vault-memory 2>/dev/null || true

# ──── 6. Boot Hermes runtime ─────────────────────────────────────────

# Per Hermes v0.14: `hermes` is the main entry-point command.
# Sub-commands include: chat, serve, cron, skills, plugins, etc.
# Default invocation starts the interactive CLI; for gateway mode
# (Telegram/Discord/etc.) use `hermes gateway start`.
#
# For Dyrne's deployment, we run gateway mode so she's reachable
# via her chosen platform surfaces (per gateway: section of
# config.yaml).

exec hermes gateway start
