# Morning Cron — Dashboard Update + Briefing

The morning cron (09:00 UTC) runs a lightweight review cycle distinct from the close-day cron. This is the procedure.

## When to use

- The daily morning cron job fires (~09:00 UTC)
- Any session where the host asks "what's the status?" at day-start

## Procedure

### 1. Read dashboard.md (create if missing)
Read `dashboard.md` at vault root. Note: current focus, three priorities (yesterday's), done list, metrics.

**If `dashboard.md` does not exist,** create it immediately. See `references/dashboard-template.md` for the canonical structure. Log the creation in the briefing ("Dashboard did not exist — created fresh"). Priorities and "Done recently" list will be blank — reconstruct from overnight work.
### 2. Read PENDING.md (check BOTH paths)

PENDING.md has existed at two locations over the vault's history. Check both:
1. `doctrine/log/PENDING.md` — the doctrine-layer location (referenced by `doctrine/index.md`). This is the **canonical** location.
2. `PENDING.md` at vault root — a legacy location.

If **neither** exists, create `doctrine/log/PENDING.md` using `references/pending-template.md`. Do NOT defer this.

If items exist at one path but not the other, merge them into `doctrine/log/PENDING.md` before working. Always read from that path for the briefing. If PENDING.md has no 🔴 items, note "No urgent items in PENDING."

### 3. Check for overnight diary entries
Check `_agent/insights/diary/` for entries dated today or last night. Use `ls` + filename date matching — NOT `find -newermt` (unreliable in this environment).

If no overnight entry exists, note it in the briefing ("No overnight diary — Dyrne didn't cycle overnight").

### 4. Set today's three priorities
Based on yesterday's work + PENDING items + derivation journey phase, set 3 priorities for today. Replace yesterday's priorities in the dashboard.

Priority format: `**Task name — detail** — context`
- Max 3
- Should look forward (what needs to happen today)
- Mark blockers explicitly ("Needs Brandon's X to unblock")

### 5. Reconcile SOUL.md version references
Before updating the dashboard, check for version drift:

1. Read `/opt/data/SOUL.md` frontmatter → note the current version (e.g., v13.0)
2. Check `dashboard.md` → does the Doctrine status line reference the same version?
3. Check `PENDING.md` → do any items reference a stale SOUL.md version?
4. If drift exists: update dashboard Doctrine line + PENDING.md item descriptions to match actual version. Close PENDING items that reference versions now superseded (the work is already done).
5. Note the reconciliation in the daily note ("Version refs reconciled vX.Y → vZ.W").

This is a lightweight check (2 file reads, quick scan) that prevents governance confusion from stale version numbers accumulating across files.

### 6. Update dashboard.md
Patch `dashboard.md` via the `patch` tool:

- **last-updated** header → today's date + "OWL morning cron"
- **Current focus** → reflect actual current state (be specific about phases complete, what's next, what's blocked)
- **Three priorities** → replace with today's 3
- **Daily routine checkboxes** → mark morning items as done (review PENDING, check diary)
- **Metrics** → reset to today's date with 0 values (filled at close-day)
### 7. Create today's daily note

Create the daily note inside the vault at `_agent/insights/daily/YYYY-MM-DD-<cron-name>.md` (relative to vault root `/opt/data/Documents/Obsidian Vault/`). **Use a suffixed filename** (e.g., `YYYY-MM-DD-morning-checkpoint.md`, `YYYY-MM-DD-hermes-research.md`) to avoid overwriting files from other cron jobs. The close-day cron (20:00 UTC) is the canonical merger — it reads all suffixed variants and merges them into the canonical `YYYY-MM-DD.md`.

**Do NOT write to `/opt/data/_agent/insights/daily/`** — that is a legacy path from an older repo structure. All daily notes, PENDING, and dashboard files live inside the vault.

The daily note should contain:
- Frontmatter (title, date, author, status)
- Day summary
- Status vs. yesterday's priorities
- Today's three priorities
- Metrics block
- PENDING items needing host
- Key insight / reflection

### 8. Compose morning briefing
The briefing is the session's final output, delivered to the configured destination. Structure:

```
☀️ Morning Briefing — YYYY-MM-DD (Day)

Dashboard updated. [N] priorities set. [N/ezero] overnight diary entries.

🔴 [N] items need your decision:
1. **Item** — what it is, why it matters, my recommendation
...

📋 Today's three priorities:
1. ...
2. ...
3. ...

📊 Status snapshot:
- Derivation: phases complete / sources done
- App: what's done / what's blocked
- Content: what's ready / what's blocked
- Held contradictions (C-### still open)
- Any overnight work summary
```

## Patch tool precautions

**ALWAYS use maximal surrounding context in `old_string` when patching `dashboard.md`.**

The dashboard has repeated section markers (e.g., `## 📋 Three priorities` appeared twice after a prior patch error). If `old_string` is too short, it can match the wrong occurrence or produce garbled diffs.

**Rule:** Include at least 3-4 lines of unique surrounding context above AND below the target text. When patching near a heading, include the heading CONTENT (not just the ## marker) plus adjacent body text.

If a patch produces a diff that looks wrong (duplicate headings, orphaned content), re-read the file before committing and fix immediately.

## Pitfalls

- **Don't overwrite the entire dashboard file.** Use `patch` with `replace` mode — surgical edits only.
- **Don't forget to reset metrics.** Morning cron sets date + zeros. Close-day cron fills actual values.
- **Don't rely on memory for what needs a host decision.** Always re-read PENDING.md fresh.
- **Don't skip the "no diary entry" note.** An absent overnight diary is information — it means Dyrne didn't run overnight, which is unusual and worth surfacing.
- **Don't propagate yesterday's stale "Done recently" list.** The done list should be reviewed each morning — items older than 2-3 days can be suppressed.
- **PENDING.md path is dual.** The doctrine index references `log/PENDING` but close-day-review writes to `PENDING.md` at vault root. Always check BOTH paths. If items exist at `log/PENDING` but not in root `PENDING.md`, merge them into root before working.
- **Daily note path (CONFIRMED 2026-06-03):** Daily notes go to `_agent/insights/daily/YYYY-MM-DD.md` INSIDE the vault at `/opt/data/Documents/Obsidian Vault/`. The morning-briefing.md reference to `/opt/data/_agent/insights/daily/` (parent repo) is LEGACY — that path is an older structure. The vault is `/opt/data/Documents/Obsidian Vault/` and all _agent/ paths are relative to it. Both morning and close-day cron write to the same path INSIDE the vault.

- **File-write collision between cron jobs (CONFIRMED 2026-06-04):** Multiple cron jobs write to `_agent/insights/daily/YYYY-MM-DD.md`. The `daily-hermes-research` cron (06:00 UTC) writes a research report to this path. The morning checkpoint cron (09:00 UTC) also writes to this path — and will **overwrite** the research report if it doesn't check first. **Before writing the daily note, always read the path first.** If another cron already wrote to it, either: (a) write to a suffixed path like `_agent/insights/daily/YYYY-MM-DD-morning-checkpoint.md`, or (b) append/merge your content into the existing file instead of overwriting. The close-day cron (20:00 UTC) is the canonical updater of the daily note — morning and research crons should write to separate suffixed files to avoid collisions.
- **PENDING.md location (CONFIRMED 2026-06-03):** Two locations exist. The doctrine index references `doctrine/log/PENDING`. The morning-briefing procedure references vault root `PENDING.md`. The canonical operative location is `doctrine/log/PENDING.md` (where the doctrine index points). When creating, use `doctrine/log/PENDING.md`. When checking, check both paths and merge if divergent.
- **TWO git repos — commit separately (UPDATED 2026-06-03):** The vault IS the git repo at `/opt/data/Documents/Obsidian Vault/`. All files — dashboard, PENDING, daily notes, everything — are inside it. Single repo, single commit. The "two repo" pattern in the morning-briefing is LEGACY from an older structure. Confirm with `git remote -v` inside the vault; commit and push from there.

- **Terminal cd with spaces fails (CONFIRMED 2026-06-04):** The terminal tool does NOT support `cd "/path/with spaces" && command` — it produces "too many arguments" errors. Use `git -C "/path/with spaces"` instead, or use the `workdir` parameter if the tool supports it. This applies to ALL vault operations since the vault path is `/opt/data/Documents/Obsidian Vault` (contains a space).
- **Reconcile SOUL.md version every morning.** Stale version references in dashboard/PENDING create governance confusion. Read SOUL.md frontmatter → check dashboard Doctrine line → check PENDING item descriptions → update all to match. Takes 2 minutes, prevents drift accumulation.

## Differences from close-day review

| | Morning cron | Close-day cron |
|---|---|---|
| Time | ~09:00 UTC | ~20:00 UTC |
| Dashboard | Updates priorities, resets metrics | Fills metrics, finalizes done list |
| Diary check | Checks for OVERNIGHT entry | Checks TODAY's entry |
| PENDING | Reviews for briefing | Updates with new host-needed items |
| Output | Morning briefing (to host) | Daily note + vault reconciliation |
| Daily note | Creates `_agent/insights/daily/YYYY-MM-DD.md` **inside the vault** (`/opt/data/Documents/Obsidian Vault/`) | Updates/expands same file; close-day adds metrics, final reflection, epistemic status |

## See also

- `references/daily-note-template.md` — daily note format (close-day)
- `references/pending-template.md` — PENDING.md format
- `references/dashboard-template.md` — dashboard.md structure (use when file is missing)
