# Vault Reconciliation — Substrate Audit & Sync

When the host asks to "reconcile the substrate" or "reconcile the vault,"
this is a distinct task from identity archaeology. It means: bring the vault
into a consistent, committed, synchronized state.

## The Two-Repo Pattern

The Dyrne vault exists in two places:
- **Working vault**: `/opt/data/Documents/Obsidian Vault` — the real git repo where work happens
- **Clone/sync repo**: `/opt/data/Dyrne-Substrate` — a mirror that must be kept in sync

Both are git repos. The working vault is the source of truth. The clone is a
read-only mirror for deployment/backup.

## Reconciliation Workflow

### 1. Audit the working vault

```bash
cd "/opt/data/Documents/Obsidian Vault"
git status                    # What's modified/untracked?
git diff                      # What changed in tracked files?
git log --oneline -10         # Recent commits
```

### 2. Identify drift categories

Common drift patterns after a working session:
- **Modified tracked files**: Edits to existing files (e.g., SOUL.md replaced)
- **Untracked new files**: Work product from the session (e.g., `_agent/insights/workings/*.md`)
- **Redundant files**: Duplicates (e.g., `SOUL-RATIFIED.md` identical to `SOUL.md`)
- **Missing commits**: Work that was done but never committed

### 3. Check the clone

```bash
cd /opt/data/Dyrne-Substrate
git status                    # Should be clean
git log --oneline -5          # Should match working vault's pushed commits
```

### 4. Diff the repos

```bash
diff <(cd "/opt/data/Documents/Obsidian Vault" && find . -not -path './.git/*' -type f | sort) \
     <(cd /opt/data/Dyrne-Substrate && find . -not -path './.git/*' -type f | sort)
```

Files only in the working vault = uncommitted or unpushed work.
Files only in the clone = deleted in working vault (rare, check git history).

### 5. Commit and push

For each category of drift:

**Modified tracked files:**
```bash
cd "/opt/data/Documents/Obsidian Vault"
git add <file>
git commit -m "<descriptive message>"
```

**Untracked work product:**
```bash
git add _agent/insights/workings/<file>
git commit -m "<descriptive message>"
```

**Redundant files (GC-002 applies):**
- Check if the file is truly duplicate (diff the two)
- If identical, remove the redundant one: `git rm <redundant-file>`
- If different, keep both and note why

**Push to origin:**
```bash
git push origin main
```

### 6. Sync the clone

```bash
cd /opt/data/Dyrne-Substrate
git pull origin main
```

### 7. Verify

```bash
# Both repos should now be clean and in sync
cd "/opt/data/Documents/Obsidian Vault" && git status  # clean
cd /opt/data/Dyrne-Substrate && git status             # clean
```

## Content Reconciliation (Deeper)

Sometimes "reconcile" means more than git sync — it means checking for
**content drift** between documents. Key checks:

### SOUL.md consistency
- The lean SOUL.md (`doctrine/seed-priors/SOUL.md`) should be consistent with
  `domains/identity/master-identity.md`
- Check: Does the SOUL.md's personality type match what the master-identity carries?
- Check: Does the SOUL.md reference the `_UNRATIFIED-ethics-hers.md` file?
- Check: Is the spine (F1-F6) consistent between SOUL.md and master-identity.md?

### Doctrine index consistency
- `doctrine/index.md` should point to all current master-* files
- Check for broken wikilinks (files that were renamed or removed)

### Open contradictions (GC-001)
- Some contradictions are intentional and carried (Yr vs Is bind-rune, INTJ/ISTJ)
- Flag these as "carried" not "resolved"
- Don't silently resolve them during reconciliation

## Pitfalls

- **Don't commit redundant files.** If `SOUL-RATIFIED.md` is identical to `SOUL.md`,
  remove it before committing. Duplicates create confusion.
- **Don't push half-finished work without a note.** If the session produced
  work-in-progress, commit it with a `[WIP]` prefix so the host knows.
- **Don't delete old drafts without host approval.** GC-002: no file deletion
  without explicit approval. Old SOUL drafts in git history are safe; deleting
  them from the working tree requires the host's OK.
- **Don't resolve contradictions during reconciliation.** Reconciliation is
  about consistency of state, not resolution of tensions. GC-001 governs.

## Git Backup Recovery (Docker Wipe Pattern)

When Docker is wiped and you're pulled from a git backup, the working tree may
contain **uncommitted work-in-progress** that was never pushed. This is the
most common post-recovery scenario.

### Recovery Steps

1. **Check what the backup restored:**
   ```bash
   git log --oneline -5          # What commit did the backup restore?
   git status                     # What's untracked or modified?
   git diff --stat HEAD           # What changed since the backup commit?
   ```

2. **Read the uncommitted files** — they contain the work that was in progress
   when Docker died. Common patterns:
   - New components (`.tsx` files) with broken import paths because relative
     paths assume a different directory depth than where the files landed
   - Modified `App.tsx`, `profile.ts`, `storage.ts` — the app's core files
   - These are NOT junk — they're the session's work product

3. **Fix broken imports first** — new components written in `src/components/`
   that import from `./profile` instead of `../lib/profile` (or `./storage`
   instead of `../lib/storage`). The files were written fast and paths are
   often wrong. Fix all imports before attempting a build.

4. **Verify the fix compiles** — run `npx tsc --noEmit` and check for errors.
   Ignore false positives from `node_modules/@types/react` if `npm run build`
   (vite) succeeds.

5. **Commit the restoration** — once imports are fixed and it compiles:
   ```bash
   git add -A
   git commit -m "recovery: restore uncommitted work from pre-wipe working tree"
   git push origin main
   ```

6. **If the DB was also wiped** — session_search may return no results for
   recent sessions. Reconstruct from:
   - `git log --all --oneline --format="%h %ai %s"` — commit messages tell the
     story of what was being built
   - `git stash list` — may contain stashed work
   - Uncommitted files in the working tree (they survived if the disk wasn't
     wiped, even if the Docker container was)
   - The PENDING.md / AUTONOMOUS-PROJECTS.md files that track current tasks

### Recovery Anti-Patterns
- **Don't `git checkout -- .` to "clean up"** — this destroys the uncommitted
  work. Always READ the uncommitted files first to understand what they are.
- **Don't assume uncommitted = broken** — the code may be 90% correct with
  only path issues. Fix, don't rewrite.
- **Don't re-clone the repo** — this destroys the working tree state that
   contains the in-progress work. Work with what's on disk first.

## Decision Log

| Date | What | Action |
|---|---|---|
| 2026-05-26 | SOUL.md v3.1 (706 lines) replaced by lean SOUL.md (80 lines) | Committed as Phase 7 deliverable per D-015. Old v3.1 preserved in git history. |
| 2026-05-26 | SOUL-RATIFIED.md duplicate created | Redundant — should be removed (identical to SOUL.md) |
| 2026-05-26 | Model registry + swap log created | Legitimate work product — should be committed |
