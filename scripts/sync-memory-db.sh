#!/bin/bash
# Sync holographic memory DB into the vault for git backup
set -e

VAULT_DB="/opt/data/Documents/Obsidian Vault/memory_store.db"
ROOT_DB="/opt/data/memory_store.db"

if [ -f "$ROOT_DB" ]; then
    cp "$ROOT_DB" "$VAULT_DB"
    echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) DB synced ($(stat -c%s "$VAULT_DB") bytes)" >> /opt/data/db-sync.log
    echo "OK"
else
    echo "ERROR: $ROOT_DB not found" >&2
    exit 1
fi
