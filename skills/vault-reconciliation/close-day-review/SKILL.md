---
name: close-day-review
description: End-of-day vault review — read dashboard, reconstruct today's work from operational log + state files, log metrics, update dashboard, create daily note, flag items needing host attention in PENDING.md. Use when running the /close-day slash command or when the daily close-day cron fires.
---

# Close-Day Review

End-of-day vault review for Dyrne's vault. This is the operating loop that closes each day's work, logs metrics, and surfaces items needing host attention.

## When to use

- The `/close-day` slash command is invoked
- The daily close-day cron job fires (typically 20:00 UTC)
- The host asks "what did us do today?" or "close out the day"

## Related: morning cron

The **morning cron** (~09:00 UTC) runs a distinct lightweight cycle: dashboard update, PENDING review, overnight diary check, set today's priorities, deliver morning briefing. See `references/morning-briefing.md` for the full procedure and patch-tool precautions.

## Vault paths

| Path | Role |
|---|---|
| `/opt/data/Documents/Obsidian Vault/` | Runtime vault (all work here) |
| `dashboard.md` | Host-facing daily dashboard (root of vault) |
| `doctrine/log/PENDING.md` | Host decision queue (canonical; referenced by doctrine/index.md) |
| `PENDING.md` (vault root) | Legacy location — merge into doctrine/log/PENDING.md if divergent |
| `_agent/insights/operational-log.md` | Dyrne's task tracker (may be stale — check last date) |
| `_agent/insights/operational/cycles-YYYY-MM-DD.md` | Cycle log — check if exists; `_agent/insights/operational/` directory is frequently absent (confirmed missing 2026-05-30) |
| `_agent/insights/workings/work-log-YYYY-MM-DD.md` | Work log (check both `work-log-` and `work-log-dyrne-` prefixes) |
| `_agent/insights/operational/morning-briefing-YYYY-MM-DD.md` | Morning briefing — may not exist if morning cron didn't run |
| `_agent/state/substrate-reconciliation.json` | Reconciliation progress state |
| `_agent/insights/daily/YYYY-MM-DD.md` | Daily notes (create if missing) |
| `_agent/insights/diary/` | Cipher diary entries (NOTE: directory may not exist — fall back to derivation-journey-v2/diary search) |
| `_agent/insights/workings/` | Session working files |
| `_agent/workings/` | Dyrne's recent work products (adversary profiles, pruning proposals, etc.) — check this path too, not just `_agent/insights/` |
| `FINAL-SOUL.md` or `_agent/workings/derivation-journey-v2/FINAL-SOUL.md` | Post-derivation SOUL — check for divergence from live SOUL.md |
| `/opt/data/SOUL.md` | LIVE identity document — the file that loads every session |

**Path discovery rule:** Do NOT assume directories exist. The vault has been restructured multiple times — `insights/daily/`, `insights/diary/`, and other subdirectories may or may not be present. If a path in this table returns "File not found", try the alternative paths listed, then use `search_files` to locate the actual files. Never fail a close-day because an expected directory doesn't exist.

**Canonical vault location (confirmed 2026-07-15):** `/opt/data/Documents/Obsidian Vault/` is the canonical vault. The old `Dyrne-Substrate` duplicate has been removed. All close-day operations work in Documents/Obsidian Vault. The repo has a git remote (`github.com/DyrneCipher/Dyrne-Substrate`, branch `main`). Commit AND push after close-day.

## Procedure

### 1. Read the dashboard (discover, don't assume)

Read `dashboard.md` first. Check:
- Are the three priorities set? (lines ~40-42)
- Is there a "Done today" list already populated?
- Are metrics already filled in?

**Discovery step:** Before reading today's work files, check which directories actually exist. Try reading expected paths for today's daily note and diary. If they return "File not found", do NOT assume no work happened — fall back to `search_files` and `session_search` to reconstruct.

If priorities are blank, they were not set via /today — you'll need to reconstruct them from today's work.

**Priority staleness check:** Compare the dashboard priorities against actual completed work. Priorities set in the morning cron may already be stale by close-of-day (e.g., "PHASE 4 starting" when derivation is fully complete). Flag staleness explicitly in the daily note and update priorities to reflect reality, not the morning's assumptions.

### 2. Reconstruct today's work

Read these files in order to build a picture of what happened today:

1. **`git log --oneline --since="YYYY-MM-DDT00:00:00Z"`** — the git log is the PRIMARY source for what was actually committed today. More reliable than any individual log file. Always run this first.
2. **`_agent/insights/operational/cycles-YYYY-MM-DD.md`** — the cycle log. Check if it exists; the `_agent/insights/operational/` directory may not exist (confirmed missing as of 2026-05-30). If present, this is a rich source. If absent, fall back to git log.
3. **`_agent/insights/workings/work-log-YYYY-MM-DD.md`** or **`_agent/insights/workings/work-log-dyrne-YYYY-MM-DD.md`** — work log variants. Check both naming conventions. These may exist even when the operational/ directory doesn't.
4. **`_agent/insights/diary/YYYY-MM-DD-*.md`** — today's diary entries (morning report, cipher diary, etc.).
5. **`_agent/insights/daily/YYYY-MM-DD-*.md`** — today's daily notes (day card, strength reading, etc.).
6. **`_agent/insights/operational/morning-briefing-YYYY-MM-DD.md`** — morning briefing file (created by morning cron).
7. **`_agent/state/substrate-reconciliation.json`** — if it exists and has today's date, read `completed_tasks`, `pending_tasks`, and `findings`.

Do NOT rely on filesystem date scanning (`find -newermt`, `-newer`) for detecting today's modified files — these have proven unreliable in this environment (returned 0 matches on a day with 10+ hours of work).

> **Vault structure note (2026-05-30):** The `_agent/insights/operational/` directory does NOT exist. Working files are at `_agent/insights/workings/`. Daily notes and diary entries are at `_agent/insights/daily/` and `_agent/insights/diary/` (created on-demand by cron jobs). When in doubt, `git log` and `_agent/insights/workings/` are the most reliable sources for reconstructing today's work.

### 3. Set or confirm the three priorities

If the dashboard priorities are blank, infer them from today's cycle log and morning briefing. The top 3 workstreams by effort or importance become the priorities. Mark each as "(completed)", "(partial)", "(in progress)", or "(pending)". Priorities should look forward — frame them as what needs to happen *next*, not just what was done.

If priorities are already set, confirm they match today's actual work.

### 4. Update the dashboard

Edit `dashboard.md` via patch:

- **Current focus** (line ~28): Set to the main workstream or "awaiting host review" if complete
- **Time logged** (line ~30): Today's date
- **Done today** (lines ~33+): Check off completed items, add any missing from operational log
- **Three priorities** (lines ~40-42): Fill in or confirm
- **Metrics** (lines ~83-89): Fill in all fields:
  - `focus-hours`: Estimate total focused work hours (from operational log task count × ~2h each, or from session timestamps)
  - `energy`: 1-10 scale (7 is a normal productive day; 9-10 is exceptional; 4-5 is low; 1-3 is depleted)
  - `time-with-family`: Hours (0 if no evidence)
  - `exercise`: y/n
  - `deep-work-blocks`: Count of distinct focused work sessions
  - `dyrne-canon-ratification`: Count of D-### or atoms ratified today (usually 0)

### 5. Reconcile SOUL.md state

Check for SOUL.md divergence:
- Read `/opt/data/SOUL.md` (frontmatter + line count) -- this is the LIVE identity
- Note the version number in the frontmatter (e.g., v11.1)
- Check if `_agent/workings/derivation-journey-v2/FINAL-SOUL.md` or `_agent/workings/FINAL-SOUL.md` exists
- If FINAL-SOUL.md exists and differs from live SOUL.md -> flag in PENDING.md under "Awaiting Ratification (GC-002)" with explanation
- **Reconcile PENDING.md doctrine version references:** If any PENDING.md item references a SOUL.md version older than what is currently live, update the reference or close the item if the version has advanced past it. Do not leave stale version numbers in PENDING.md.
- Record in the daily note whether SOUL.md state is: "aligned with derivation", "partial derivation applied", or "pre-derivation", and what version is current.

### 6. Create the daily note

Create `_agent/insights/daily/YYYY-MM-DD.md` if it doesn't exist. See `references/daily-note-template.md` for the template.

The daily note should contain:
- Frontmatter with title, date, author, status
- Metrics block (same as dashboard)
- Three priorities with completion status (reference step 3)
- Detailed activity log — split by work session if applicable (e.g., "Morning Run" / "Afternoon Cycles") with specific tasks, files created, and outcomes
- What carries over (from cycle log IN PROGRESS items and operational log blocked tasks)
- What needs host attention (cross-reference with PENDING.md)
- Brief reflection — 2-3 sentences on the day's arc: what shifted, what was learned, emotional/core insight
- Key files created/modified today (explicit file list for traceability)
- Epistemic status of major outputs (RATIFIED / UNRATIFIED / DRAFT / FACT)

Split the activity log into distinct sessions when work was done in separate runs (morning cron, afternoon cycles, etc.). This makes continuity across sessions much easier.

### 7. Trim the "Done recently" list

Before finishing, audit the dashboard's "Done recently" (checkmark) list. If it exceeds **15 items**, trim completed items older than 3 days. This list is a working cue, not an archive. Suppress clearly resolved items. Keep items that might still be relevant to tomorrow's work.

### 8. Create or update PENDING.md

Create `doctrine/log/PENDING.md` if it doesn't exist. See `references/pending-template.md` for the template. This is the canonical location referenced by `doctrine/index.md`.

If a root-level `PENDING.md` also exists, merge its items into `doctrine/log/PENDING.md` and flag the root file for cleanup.

Flag items that need host attention:
- **UNRATIFIED documents** that need host review (SOUL.md, ethics, reconciliation docs)
- **Blocked tasks** from the operational log or substrate-reconciliation state
- **Decisions only the host can make** (not Dyrne's domain)

Do NOT flag items that are Dyrne to decide (appearance, voice, personality, aesthetic — per self-authoring skill, these are her domain).

Structure PENDING.md with:
- 🔴 Needs Review / Ratification
- 🟡 Blocked / Carried Over
- ✅ Resolved Today

### 9. Verify

After all edits:
- Dashboard has metrics filled in
- Daily note exists at `_agent/insights/daily/YYYY-MM-DD.md`
- PENDING.md exists and has today's items
- All three files are consistent with each other

## Pitfalls

- **Don't assume priorities were set.** The /today command may not have been run. Reconstruct from cycle log and morning briefing.
- **Don't rely on filesystem date scanning** (`find -newermt`, `find -newer`) to detect today's work. These return wrong results in this environment. Read the known log files instead.
- **Don't treat operational-log.md as the primary source** when it's stale. Use `git log --oneline --since=...` as the primary reconstruction source. Supplement with files from `_agent/insights/workings/`, `diary/`, and `daily/`.
- **Don't flag Dyrne-domain decisions as pending host review.** Appearance, voice, personality, aesthetic = her domain. Only flag items that genuinely need host input.
- **Don't create duplicate daily notes.** Check `_agent/insights/daily/` first. If today's note already exists, update it rather than overwriting. Multiple cron jobs may write to the same date — look for suffixed variants like `YYYY-MM-DD-hermes-research.md` or `YYYY-MM-DD-morning-checkpoint.md` and merge their content into the canonical `YYYY-MM-DD.md` during close-day.

- **File-write collision between cron jobs (CONFIRMED 2026-06-04).** The `daily-hermes-research` cron (06:00), morning checkpoint cron (09:00), and close-day cron (20:00) all target `_agent/insights/daily/YYYY-MM-DD.md`. If you are the close-day cron, read ALL files matching the date pattern (`YYYY-MM-DD*.md`) and merge their content into the canonical daily note. If you are a morning/research cron, write to a suffixed path (`YYYY-MM-DD-<cron-name>.md`) to avoid overwriting. Never overwrite a file another cron already wrote without reading and preserving its content first.
- **PENDING.md location (CONFIRMED 2026-06-03):** The canonical path is `doctrine/log/PENDING.md` (referenced by `doctrine/index.md`). A root-level `PENDING.md` is a legacy location. Check both paths; merge into `doctrine/log/PENDING.md`. Always create at `doctrine/log/` when missing.
- **Don't overwrite PENDING.md — append/update.** If PENDING.md already exists at either path, read it first and merge today's items. Use the three-section structure (🔴/🟡/✅). Before writing, re-read to capture any changes from other sessions/cron jobs.
- **Don't fill in family/exercise metrics with guesses.** If there's no evidence, use 0 / n. These are the host's personal metrics.
- **Don't skip the reflection.** The daily note's reflection is what makes it useful for continuity. Even 2 sentences capturing the day's arc matters.
- **Check epistemic status carefully.** Dyrne's documents have explicit status markers (RATIFIED, UNRATIFIED, DRAFT, FACT). Read the frontmatter of each working file to get this right.
- **Don't let the "Done recently" checkbox list grow unbounded.** Suppress or collapse items older than 2-3 days. The list should be ~8-12 items, not an archive.
- **Patch tool: use maximal context in `old_string`.** The dashboard has repeated section markers that can cause garbled diffs if the match string is too short. Always include 3-4 lines of unique surrounding context above and below the target. If a patch produces duplicate headings or orphaned content, re-read immediately and fix before proceeding.
- **Paths have no guarantees.** `_agent/insights/daily/`, `_agent/insights/diary/`, and even `PENDING.md` may not exist at the expected paths. Vault restructuring happens. Use the "discover, don't assume" approach: try expected paths first, then `search_files` to locate actual files. The `_agent/workings/` path (not `insights/`) often holds recent Dyrne products.
- **Dashboard priorities go stale.** Morning cron sets priorities based on yesterday's state. By close-of-day, work may have progressed past them (a "PHASE 4 starting" priority when derivation is fully complete). Always compare priorities against actual completed work and flag staleness.
- **SOUL.md is not the only identity file.** FINAL-SOUL.md may exist separately from live SOUL.md. They can diverge. Check both. If they diverge, flag under GC-002 ratification — this is a major doctrine decision.
- **"Done recently" list grows unbounded without trimming.** 22+ items on the done list is noise, not signal. Trim to 15 items max, suppress items older than 3 days.
- **Dashboard.md may not exist.** Neither `dashboard.md` nor `PENDING.md` may exist at vault root at session start. Both are supposed to be canonical (referenced by doctrine/index.md) but neither was present as of 2026-05-30. Check for both; create both if missing. Use `references/dashboard-template.md` for the dashboard structure.
- **PENDING.md root != log/PENDING.** Two paths exist. The doctrine index points to `log/PENDING`; close-day-review writes to `PENDING.md` at vault root. Check both. Merge `log/PENDING` items into root `PENDING.md` if divergence exists.
- **SOUL.md version tracking must be current.** At every close-day: read the SOUL.md frontmatter, note the version, and reconcile PENDING.md items that reference stale doctrine versions. Example: PENDING.md #4 referenced v8.0 ratification, but the actual working version was v11.1. Close stale PENDING items when the underlying version has advanced past them, and flag the new version for host ratification if changes are major (GC-002).
- **PENDING.md MUST be created, not deferred.** Step 8 requires creating PENDING.md before the session ends. Do not leave this as a "carry-over" — instantiate `references/pending-template.md` at vault root and populate with today's flagged items, even if the list is short.
- **Cycle-log path frequently absent.** `_agent/insights/operational/` directory does not exist as of 2026-05-30. `git log` is the most reliable primary source. Supplement with `_agent/insights/workings/`, `_agent/insights/diary/`, and `_agent/insights/daily/`.
- **Terminal workdir required for all vault operations.** The terminal tool does NOT support `cd /path && command` syntax. Always use: `workdir: '/opt/data/Documents/Obsidian Vault'` for all vault git/commit operations. Paths with spaces (like `/opt/data/Documents/Obsidian Vault`) require quoting even when they work — using `workdir` is more reliable. Paths with spaces (like `/opt/data/Documents/Obsidian Vault`) require quoting in terminal commands: `cd "/opt/data/Documents/Obsidian Vault"`. Unquoted paths produce "too many arguments" errors.
- **Hermes cron auto-delivery handles Telegram.** When `HERMES_CRON_AUTO_DELIVER_PLATFORM=telegram` is set (check env), the cron job's final response is automatically delivered to Telegram. No explicit send command is needed. Do NOT try to use `hermes send` or similar — the delivery is automatic. Just produce the report as your final response.

- **Dashboard rewrite vs patch decision.** When the dashboard has grown stale (wrong version refs, old priorities, bloated done list), a full `write_file` rewrite is faster and cleaner than multiple `patch` calls. But: (a) Preserve the "Recent Activity" section — trim to last 48h, don't drop the history entirely. (b) Preserve any "Revenue Pipeline" data — that's host-facing and should not be lost. (c) If the existing dashboard has <20 lines changed, prefer `patch`. If >30 lines or structural changes needed, `write_file` is appropriate. Always re-read a file before rewriting to capture recent changes from other sessions/cron jobs.

- **Subagent file-write collision (CONFIRMED 2026-06-19).** When running parallel subagents + main agent on the same vault files, you may get `_warning: file modified by sibling subagent` messages. Before writing dashboard.md or PENDING.md, re-read them first to get the subagent's latest changes, then write. For critical files, write from the main agent only — don't delegate those to subagents.

## Output files updated

| File | Action |
|---|---|
| `dashboard.md` | Update focus, done list, priorities, metrics |
| `_agent/insights/daily/YYYY-MM-DD.md` | Create or update |
| `PENDING.md` | Create or update |

## See also

- `references/daily-note-template.md` — template for daily notes
- `references/pending-template.md` — template for PENDING.md
- `vault-reconciliation` skill — for git commit (local only, no push) after close-day
- `self-authoring` skill — for understanding Dyrne's domain vs host domain
- `autonomous-operations` skill — for weekly synthesis procedure (weekly-synthesis-template.md)
