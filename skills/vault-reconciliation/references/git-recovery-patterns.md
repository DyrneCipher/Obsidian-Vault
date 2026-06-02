# Git Recovery Patterns

Dyrne's two-repo setup creates specific recovery scenarios. This file documents proven patterns.

## The Two Repos (Reminder)

| Repo | Path | Remote | Branch |
|---|---|---|---|
| Working vault | `/opt/data/` | None | `master` |
| Substrate (GitHub) | `/opt/data/Dyrne-Substrate/` | `DyrneCipher/Dyrne-Substrate.git` | `main` |

## Pattern: Push Rejection with Remote Ahead

**Symptom:** `git push origin main` → "fetch first" / "Updates were rejected"

**Cause:** Remote has commits you don't have locally (another cron job pushed, or host pushed).

**Fix:**
```bash
cd /opt/data/Dyrne-Substrate
git pull --rebase origin main
# resolve any conflicts → git add → git rebase --continue
git push origin main
```

## Pattern: Multi-Commit Rebase with Local Edits (2026-07-14)

**Symptom:** `git pull --rebase` produces conflicts on files you've already edited locally, AND the rebase queue has multiple commits (e.g., morning cron commit + evening cron commit), AND `--ours` during rebase means HEAD (remote's version) NOT your working tree.

**Example scenario:** Morning cron wrote PENDING.md + dashboard.md (commit A). Evening cron writes same files (commit B). Both are queued for rebase. Remote has diverged to June 19. You've got local edits from this B-loop session.

**Fix sequence:**
```bash
# 1. Pull + rebase
git pull --rebase origin main

# 2. For EACH conflicting commit in the queue:
git checkout --ours PENDING.md dashboard.md
git add PENDING.md dashboard.md
git rebase --skip
# Repeat until rebase is done. For N queued commits, you'll skip N times.

# 3. Your edits from the skipped commits are lost. Re-apply them manually.
# Read current state first:
cat PENDING.md | head -5
# Then patch/write your changes back.

# 4. Commit your re-applied changes
git add -A
git commit -m "B-loop YYYY-MM-DD: description"

# 5. Push
git push origin main
```

**Key insight:** `--ours` in rebase = HEAD being rebased ONTO (the remote's version), NOT "your" version. Your working tree edits get wiped. You must re-apply after rebase completes.

## Pattern: Git Repo Corruption (2026-06-02)

**Symptom:** `git pull --rebase` fails with "missing blob object", `git gc` fails with "Failed to traverse parents"

**Fix:** Nuclear option that preserves all files:
```bash
git checkout --orphan new_main
git add -A
git commit -m "Rebuild: all files preserved from corruption"
git branch -D main
git branch -m new_main main
```
Destroys commit history but preserves all working files.
