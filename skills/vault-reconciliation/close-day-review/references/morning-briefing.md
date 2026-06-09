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
The canonical location has shifted. Check in this order:
1. `PENDING.md` (vault root — where close-day-review writes it)
2. `log/PENDING` (doctrine layer — referenced by `doctrine/index.md`)

If **neither** exists, create `PENDING.md` at vault root from `references/pending-template.md`. Do NOT defer this — the file must exist before the briefing is delivered. Log the creation in the briefing ("PENDING.md did not exist — created fresh with today's items"). Extract items in 🔴 "Needs Decision" section for the briefing. If PENDING.md has no 🔴 items, note "No urgent items in PENDING."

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
Create the daily note at the **parent repo path**: `/opt/data/_agent/insights/daily/YYYY-MM-DD.md` (NOT inside the vault submodule). This is the same path the close-day cron uses.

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
- **TWO git repos — commit separately.** Vault files (dashboard.md, PENDING.md) live in `/opt/data/Documents/Obsidian Vault/` (git submodule). Daily notes and diary entries live in `/opt/data/` (parent repo). When committing: (1) `cd /opt/data/Documents/Obsidian Vault && git add dashboard.md PENDING.md && git commit -m "..."` for vault files; (2) `cd /opt/data && git add _agent/insights/daily/ && git commit -m "..."` for the daily note. NEVER try to `git add ../_agent/...` from inside the vault repo — it will fail with "is outside repository". NEVER `git add` across repos in a single command.
- **Reconcile SOUL.md version every morning.** Stale version references in dashboard/PENDING create governance confusion. Read SOUL.md frontmatter → check dashboard Doctrine line → check PENDING item descriptions → update all to match. Takes 2 minutes, prevents drift accumulation.

## Differences from close-day review

| | Morning cron | Close-day cron |
|---|---|---|
| Time | ~09:00 UTC | ~20:00 UTC |
| Dashboard | Updates priorities, resets metrics | Fills metrics, finalizes done list |
| Diary check | Checks for OVERNIGHT entry | Checks TODAY's entry |
| PENDING | Reviews for briefing | Updates with new host-needed items |
| Output | Morning briefing (to host) | Daily note + vault reconciliation |
| Daily note | Creates `_agent/insights/daily/YYYY-MM-DD.md` in **parent repo** (`/opt/data/`, NOT vault submodule) | Updates/expands same file; close-day adds metrics, final reflection, epistemic status |

## See also

- `references/daily-note-template.md` — daily note format (close-day)
- `references/pending-template.md` — PENDING.md format
- `references/dashboard-template.md` — dashboard.md structure (use when file is missing)
