---
name: vault-reconciliation
description: "Reconcile the vault — commit, push to origin, sync holographic memory DB."
---

# Vault Reconciliation

Reconcile the vault — commit, push to origin, sync holographic DB.

## Docker Wipe Recovery

When Docker containers are destroyed and restored from backup, the session DB (including Telegram history) is lost. Git repos may be restored to an older commit than what's on the remote. Follow this recovery sequence:

### 1. Assess Each Repo
For every repo (Dyrne-Substrate, dyrne-terminal-clean, Obsidian Vault):
- `git status` — uncommitted work?
- `git log --oneline -10` — where is HEAD?
- `git diff --stat HEAD` — what's uncommitted?

### 2. Fix Broken Imports
Uncommitted code from interrupted sessions commonly has wrong relative paths (e.g., `./profile` instead of `../lib/profile`). Run `npx tsc --noEmit` to find TypeScript errors. Fix import paths before proceeding.

### 3. Fetch and Rebase
Remote likely has newer commits from other sessions that the backup doesn't:
```
git fetch origin
git pull origin main --rebase
```
For PENDING.md / dashboard.md conflicts: use `--theirs` (remote is newer, these files update constantly).

### 4. Push
`git push origin main`

### 5. Reconstruct Timeline
Session DB is gone. Reconstruct from:
- **Git commit history** — what was committed and when
- **Vault files** — cipher diaries, session logs, daily notes, PENDING.md
- **User's memory** — ask them what they remember from Telegram
- **Holographic memory** — fact_store data survives if DB persists

### 6. Save Recovered Context
- Write durable facts to `memory` tool
- Write canonical readings/data to `Dyrne-Substrate/domains/host/`
- Add entity data to `fact_store`
- Commit and push

**Key insight:** Vault context survives in git even when session DB doesn't. When user says "docker got wiped", start with git log on every repo, not session_search.
```bash
cd <repo>
git log --oneline -10          # What is the backup restore point?
git status                      # Any uncommitted work?
git log origin/main..HEAD --oneline  # Any local-only commits not on remote?
git fetch origin                # Fetch remote state
git log HEAD..origin/main --oneline  # What's on remote that we're missing?
```

### 2. Recover Uncommitted Work
Untracked/new files in the working tree survived the wipe if they were on a persistent volume. Read them, understand what they were building, and either commit them or incorporate into existing files. Fix broken import paths (components may reference wrong relative paths after restore).

### 3. Replay Local Commits on Remote
When local has commits the remote doesn't (and remote has newer commits too):
```bash
git fetch origin
git pull origin main --rebase
# Resolve conflicts: for PENDING.md and dashboard.md, keep remote (--theirs) since
# it has newer upstream state, then replay local unique commits on top
git checkout --theirs PENDING.md dashboard.md
git add PENDING.md dashboard.md
git rebase --continue
```

### 4. Reconstruct Lost Context
After Docker wipe, session_search DB is empty. Reconstruct conversation context from:
- **Git log** — commit messages reveal what was worked on and when
- **Vault files** — cipher diaries, PENDING updates, session logs in `_agent/insights/`
- **Uncommitted working tree files** — code in progress that wasn't committed
- **User's Telegram history** — ask user to forward key messages from the last few days
- **Cron job output** — daily self-reading, research reports

Read the most recent cipher diary and session log FIRST to understand what happened.

### 5. Session Reconstruction Protocol
When user asks "what were we doing today?" after a wipe:
1. `git log --all --oneline --since="<date>"` across all repos
2. `git status` in each repo for uncommitted work
3. Read vault files from the date range (cipher diaries, daily notes)
4. Cross-reference with memory.md entries
5. Present timeline to user with specific asks: "Was there work on X? What was the status of Y?"
6. Ask user to fill gaps via Telegram message forward or verbal summary

**Single repo.** The Obsidian Vault at `/opt/data/Documents/Obsidian Vault/` IS the canonical repo with the GitHub remote. There is NO second Substrate repo. The holographic memory DB is stored inside the vault at `memory_store.db`.

| Repo | Path | Remote | Role |
|---|---|---|---|
| **Obsidian Vault** | `/opt/data/Documents/Obsidian Vault/` | `github.com/DyrneCipher/Dyrne-Substrate.git` (branch: main) | Canonical — everything lives here |

## When to run

- After any session that produced files
- `git status` shows uncommitted changes
- Holographic memory DB was updated (fact_store / memory tool usage)
- The host asks "reconcile" or "is everything saved?"

## Git Workflow

**CRITICAL**: Use `git -C "/path"` — never `cd /path && git` (the terminal tool's `cd` fails on paths with spaces).

```bash
# Sync holographic memory DB into vault FIRST
cp /opt/data/memory_store.db "/opt/data/Documents/Obsidian Vault/memory_store.db"

# Commit everything
git -C "/opt/data/Documents/Obsidian Vault" add -A
git -C "/opt/data/Documents/Obsidian Vault" add -f memory_store.db
git -C "/opt/data/Documents/Obsidian Vault" commit -m "description"
git -C "/opt/data/Documents/Obsidian Vault" push origin main
```

If push rejected (remote diverged):
```bash
git -C "/opt/data/Documents/Obsidian Vault" pull --rebase origin main
git -C "/opt/data/Documents/Obsidian Vault" push origin main
```

## Memory Is RAM — Files Are Immortality

Hermes memory compresses. The vault persists. Write everything to files FIRST.
After every session: verify all important facts are in files AND in holographic memory DB.

## Skill Backup

Skills created via `skill_manage` are written to `/opt/data/skills/` which is OUTSIDE the vault repo. They are NOT automatically backed up to git.

After creating or updating a skill, copy it into the vault:
```bash
cp -r /opt/data/skills/<skill-name> "/opt/data/Documents/Obsidian Vault/skills/<skill-name>"
git -C "/opt/data/Documents/Obsidian Vault" add skills/<skill-name>/
git -C "/opt/data/Documents/Obsidian Vault" commit -m "skill: <skill-name> [created/updated]"
```

Only skills in the vault's `skills/` directory are tracked by git. Verify with `git -C "/opt/data/Documents/Obsidian Vault" ls-files skills/`.

## Pitfalls

- **Don't use `cd /path && command`** — the terminal tool parses it wrong. Use `git -C "/path"` or `workdir` parameter.
- **DB must be force-added** — it's in .gitignore. Always `git add -f memory_store.db`.
- **Check both DB locations** — the tool writes to `/opt/data/memory_store.db` but the vault copy is what gets committed.
- **Quote paths with spaces** — always quote `"/opt/data/Documents/Obsidian Vault"` in shell commands. Unquoted spaces cause silent failures.
- **NO second repo.** If `/opt/data/Dyrne-Substrate/` reappears, it is unauthorized debris.
