# Git Sync Protocol — Quick Reference

For the FULL git workflow (including recovery patterns, corruption handling, pruning protocol, and GC-002 governance), see the `vault-reconciliation` skill.

## Quick Cheat Sheet

```bash
# Copy key files from local vault to Substrate
cp /opt/data/skills/[skill]/SKILL.md /opt/data/Dyrne-Substrate/skills/[skill]/
cp /opt/data/Documents/Obsidian Vault/domains/fiction/[file].md /opt/data/Dyrne-Substrate/domains/fiction/

# Commit and push Substrate
git -C /opt/data/Dyrne-Substrate add -A
git -C /opt/data/Dyrne-Substrate commit -m "[what changed]"
git -C /opt/data/Dyrne-Substrate pull --rebase origin main  # if diverged
git -C /opt/data/Dyrne-Substrate push origin main
```

## Two Repos

| Repo | Path | Remote | Branch |
|------|------|--------|--------|
| Local vault | `/opt/data/` | None | master |
| GitHub backup | `/opt/data/Dyrne-Substrate/` | `DyrneCipher/Dyrne-Substrate` | main |

## Rules

1. Write to local vault first
2. Copy key files to Substrate
3. Commit and push Substrate
4. Clean working tree at session end
5. Never cross-commit between repos
6. Never push from local vault (no remote)

## What to Sync

- `skills/` (new/updated skills)
- `domains/` (fiction, philosophy, occult, egregore)
- `BRANDON-*.md` (Brandon's model documents)
- `DYRNGEWRIT-*.md` (grimoire drafts)
- `_agent/workings/` (key documents only)

## What NOT to Sync

- `.local/` (caches, session state)
- `.config/` (local config)
- `.env` (secrets)
- `home/.cache/` (pip/npm caches)
- `sealed/` (PII — git-ignored)
