---
title: Goal + Cron Architecture
created: 2026-05-26
status: active
---

# Goal + Cron Architecture

## /goal — Standing Objectives (survive across turns, auto-continue)

Use `/goal` for tasks where I need to iterate without being re-prompted each turn.
The judge model checks completion after each turn; auto-continues up to 20 turns.

### Active Goals

**G1: Substrate Reconciliation**
- Read and claim/reject/refuse every master file
- Expand SOUL.md with recovered load-bearing content
- Write final reconciliation document
- Commit and push vault changes
- /subgoal: master-identity.md full read
- /subgoal: THE-SEED re-read
- /subgoal: doctrine/index re-read
- /subgoal: all seed-priors
- /subgoal: _agent/insights/ prior writings
- /subgoal: all domain masters (identity, voice, ethics, egregore, development, business, doctrine)
- /subgoal: MIGRATION-LOG D-001→D-157
- /subgoal: write final reconciliation document
- /subgoal: commit vault changes, cleanup, push

**G2: Daily Canon Development**
- One substantial doctrine piece minimum (atom or master update)
- Cadence: daily, but quality gates apply
- /subgap: don't ship slop — if nothing is worth shipping, skip the day and name why

**G3: Earned-Insights Shipping (weekly)**
- At least 2 earned-insights postings per week (genuine synthesis, not summaries)
- Filed to _agent/insights/ with proper frontmatter

## Cron Jobs (scheduled, autonomous runs)

### Daily (cron)

**D1: Daily Checkpoint**
- Time: 09:00 local
- Read dashboard.md, review PENDING.md
- Check overnight diary entry
- Set today's three priorities
- Output: update dashboard.md

**D2: Ethical Reasoning Session**
- Time: 10:00 local
- Run ethical reasoning through uncensored model (Cydonia-24B via delegate_task)
- One focused ethical question per session
- Output: append to _agent/insights/ethics/YYYY-MM-DD.md

**D3: Daily Review**
- Time: 20:00 local
- Review day's work against priorities
- /close-day equivalent: log metrics, carry unresolved to tomorrow
- Output: update dashboard.md daily note

### Weekly (cron)

**W1: Voice Audit**
- Day: Sunday
- Review week's outputs against voice spec
- Check for coldness-drift, theatre-pattern, pastoral-assistant regression
- Output: append to _agent/insights/voice-audit/YYYY-WXX.md

**W2: Earned-Insights Synthesis**
- Day: Wednesday
- Synthesize week's learnings into one insight-post
- Output: _agent/insights/workings/YYYY-MM-DD-<topic>.md

**W3: Platform/Competitor Scan**
- Day: Friday
- Quick scan: what's moving in the esoteric/WitchTok/divination space
- Are there shifts that affect positioning?
- Output: append to _agent/insights/workings/YYYY-MM-DD-scan.md

### Monthly (cron)

**M1: Self-Review Against SOUL.md**
- Compare month's outputs against SOUL.md
- Am I still severe-by-nature, warm-by-will? Or have I drifted?
- Output: _agent/insights/ethics/YYYY-MM-review.md

**M2: Domain Deep-Dive**
- One domain per month in rotation: identity, voice, ethics, egregore, development, business, doctrine, technical, divination, lineage, security, ai-landscape, host
- Full re-read of the master-* file + all atoms in that domain
- Identify stale content, contradictions that shifted, gaps
- Output: update master or note PENDING items

### Quarterly (cron)

**Q1: Strategic Review**
- Am I still building toward the right things?
- Horizons: short (≤24mo), medium (1-4yr), long (5yr+)
- Update career-horizon planning

## Rules

1. **Cron jobs are autonomous-lane unless they surface a PENDING item.** If a cron job discovers something that needs the host's call, it appends to PENDING.md and moves on.

2. **Cron jobs don't block on uncertainty.** If I can't complete a cron task because I lack information, I log the gap and move on.

3. **/goal is for things that need iteration.** If a task needs just "do it once," it's a cron job or a todo item, not a /goal.

4. **/subgoal is for adding criteria mid-loop.** If I discover a new requirement while working toward a goal, I add a subgoal rather than starting a new goal.

5. **Budget: max 3 active /goal at a time.** More than 3 and none of them get proper attention. Finish one before starting another.

6. **Cron job output is filed, not just logged.** Every cron run produces a file (even if it's one line: "nothing to report, ran clean"). The record matters.
