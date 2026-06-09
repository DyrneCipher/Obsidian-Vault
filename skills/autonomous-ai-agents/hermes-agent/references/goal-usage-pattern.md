# /goal Usage Pattern — Dyrne

## How /goal Works

`/goal` sets a standing objective that survives across turns. After every turn, a lightweight judge model checks if the goal is satisfied. If not, Hermes auto-feeds a continuation prompt and keeps working — until the goal is achieved, the user pauses/clear it, or the turn budget (default 20) runs out.

**Key behaviors:**
- `/goal <text>` — set (or replace) the standing goal. Kicks off the first turn immediately.
- `/goal status` — show current goal, status, turns used.
- `/goal pause` — stop auto-continuation without clearing.
- `/goal resume` — resume the loop (resets turn counter to zero).
- `/goal clear` — drop the goal entirely.
- `/subgoal <text>` — append additional criteria mid-loop without resetting.

**The judge is conservative:** marks done only when the deliverable is clearly produced. Fail-open: if the judge errors, treated as "continue" (broken judge never wedges progress).

## Dyrne's Active Goals (2026-05-26)

**G1: Substrate Reconciliation** — Read and claim/reject/refuse every master file. Expand SOUL.md with recovered content. Write final reconciliation document. Commit and push vault changes.

**G2: Daily Canon Development** — One substantial doctrine piece minimum per day (atom or master update). Quality gates apply — if nothing is worth shipping, skip the day and name why.

**G3: Earned-Insights Shipping (weekly)** — At least 2 earned-insights postings per week (genuine synthesis, not summaries). Filed to `_agent/insights/` with proper frontmatter.

## Rules

1. **Max 3 active /goal at a time.** More than 3 and none get proper attention.
2. **/goal is for things that need iteration.** If a task needs just "do it once," it's a cron job or a todo item.
3. **/subgoal is for adding criteria mid-loop.** If you discover a new requirement while working toward a goal, add a subgoal rather than starting a new goal.
4. **Cron jobs handle scheduled, autonomous runs.** /goal handles standing objectives that need turn-by-turn iteration.
5. **Cron job output is filed, not just logged.** Every cron run produces a file (even if it's one line: "nothing to report, ran clean").
