---
name: vault-reconciliation
description: "Reconcile the vault — commit, push to origin, sync holographic memory DB."
---

# Vault Reconciliation

## Current Architecture (2026-07-15)

**Single repo.** The Obsidian Vault at `/opt/data/Documents/Obsidian Vault/` IS the canonical repo with the GitHub remote. There is NO second Substrate repo.

| Repo | Path | Remote | Role |
|---|---|---|---|
| **Obsidian Vault** | `/opt/data/Documents/Obsidian Vault/` | `github.com/DyrneCipher/Dyrne-Substrate.git` | Canonical — everything lives here |

The holographic memory DB is stored inside the vault at `memory_store.db` and tracked via `git add -f` (overrides .gitignore).

## When to run

- After any session that produced files
- `git status` shows uncommitted changes
- Holographic memory DB was updated
- The host asks "reconcile" or "is everything saved?"

## Git Workflow

**CRITICAL**: Hermes's bash parser rejects `cd /path && command`. Use `workdir` parameter or separate commands.

```bash
# Commit everything
git -C "/opt/data/Documents/Obsidian Vault" add -A

# Force-add the holographic DB (gitignored but tracked)
git -C "/opt/data/Documents/Obsidian Vault" add -f memory_store.db

# Commit with descriptive message
git -C "/opt/data/Documents/Obsidian Vault" commit -m "description"

# Push to origin
git -C "/opt/data/Documents/Obsidian Vault" push origin main
```

If push is rejected (remote diverged):
```bash
git -C "/opt/data/Documents/Obsidian Vault" pull --rebase origin main
git -C "/opt/data/Documents/Obsidian Vault" push origin main
```

## Holographic Memory DB Backup

After any session that used fact_store or memory tools:

```bash
# DB is already inside the vault at /opt/data/Documents/Obsidian Vault/memory_store.db
# But the tool writes to /opt/data/memory_store.db
# So sync it in:
cp /opt/data/memory_store.db "/opt/data/Documents/Obsidian Vault/memory_store.db"
git -C "/opt/data/Documents/Obsidian Vault" add -f memory_store.db
```

The script `scripts/sync-memory-db.sh` does this — call it or do it manually.

## Memory Is RAM — Files Are Immortality

Hermes memory compresses. The vault persists. Write everything to files FIRST.

## Pitfalls

- **Don't use `cd /path && command`** — the terminal tool parses it wrong. Use `workdir` or separate calls.
- **DB must be force-added** — it's in .gitignore. Always `git add -f memory_store.db`.
- **Check both DB locations** — the tool writes to `/opt/data/memory_store.db` but the vault copy is what gets committed.
