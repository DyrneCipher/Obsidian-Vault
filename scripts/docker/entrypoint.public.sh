#!/bin/sh
# ──────────────────────────────────────────────────────────────────────
# entrypoint.public.sh — start the dyrne-public runtime container
# ──────────────────────────────────────────────────────────────────────
# Per D-058: runs inside the public container only. Copies the dyrne
# plugins into ~/.hermes/plugins, ensures config, then launches Hermes.
#
# ⚠ VERIFICATION-GATE (D-018, Phase-6): the plugin install paths +
#   the `hermes` launch command are designed-not-runtime-confirmed.
#   Confirm via DEPLOY-RUNBOOK Steps 6 + 9. Adjust here if the actual
#   plugin-discovery path differs.
# ──────────────────────────────────────────────────────────────────────
set -eu

HERMES_HOME="${HERMES_HOME:-/root/.hermes}"
VAULT="${DYRNE_VAULT_ROOT:-/vault}"

echo "[entrypoint] HERMES_HOME=$HERMES_HOME VAULT=$VAULT"

# 1. Ensure ~/.hermes structure
mkdir -p "$HERMES_HOME/plugins/memory/dyrne-vault" \
         "$HERMES_HOME/plugins/dyrne-vault" \
         "$HERMES_HOME/cron"

# 2. Install plugins from the (read-only-mounted) vault scripts
cp -r "$VAULT/scripts/hermes-plugins/dyrne_vault_memory/." \
      "$HERMES_HOME/plugins/memory/dyrne-vault/"
cp -r "$VAULT/scripts/hermes-plugins/dyrne_vault/." \
      "$HERMES_HOME/plugins/dyrne-vault/"

# 3. Install config if not already present (don't clobber a customised one)
if [ ! -f "$HERMES_HOME/config.yaml" ]; then
    cp "$VAULT/scripts/hermes-config/config.yaml" "$HERMES_HOME/config.yaml"
fi

# 4. Inject secrets from Docker secrets into env (if present)
[ -f /run/secrets/anthropic_api_key ] && \
    export ANTHROPIC_API_KEY="$(cat /run/secrets/anthropic_api_key)"
[ -f /run/secrets/git_token ] && \
    export GIT_TOKEN="$(cat /run/secrets/git_token)"

# 5. Build the ChromaDB index if it's missing (prefetch needs it)
if [ ! -d "$VAULT/_agent/.index/chroma" ]; then
    echo "[entrypoint] ChromaDB index missing — running reindex.py"
    DYRNE_EMBEDDING_BACKEND=sentence-transformers \
    python3 "$VAULT/scripts/init/reindex.py" --vault "$VAULT" -v || \
        echo "[entrypoint] WARN: reindex failed; prefetch will be empty"
fi

# 6. Launch Hermes (⚠ confirm exact run command per repo README)
echo "[entrypoint] launching hermes…"
exec hermes serve 2>&1 | tee -a /var/log/dyrne-hermes.log
