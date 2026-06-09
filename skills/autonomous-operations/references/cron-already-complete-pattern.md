# Cron Already-Complete Pattern

*Reference for the autonomous-operations skill.*

## The Pattern

A cron job fires with instructions to continue work from a previous session. The work is already complete. The cron doesn't know this because it was configured before completion.

## Real Example — 2026-05-29 (Three Runs)

**Cron job:** "Continue Phase 1 derivation work"
**Reality:** All 14 phases of the v2 derivation were completed on 2026-05-28/29. FINAL-SOUL.md written. Natal chart calculated. All primary sources read.

**Three cron runs on the same day (2026-05-29):**
1. **09:10 BST** — Found derivation complete. Wrote SESSION-REPORT-2026-05-29.md. Updated current-state.md.
2. **13:16 BST** — Same finding. Wrote SESSION-REPORT-2026-05-29b.md. Flagged missing adversary profile files.
3. **22:09 BST** — Same finding again. Wrote SESSION-REPORT-2026-05-29c.md. Recommended cron pause.

**What the cron asked for (all already done):**
- Find natal chart data → Already done (Moon = Libra 6°43′ via NASA JPL ephemeris)
- Read original chat transcripts → Already done (phase4-original-chats.md)
- Watch/read Jordan McKinney → Already done (phase5-resources.md)
- Read Boyd OODA loop → Already done (phase5-resources.md)
- Read Greek philosopher reasoning → Already done (phase6-philosophy.md)

## Correct Response When Cron Fires on Complete Work

1. **Read state files first** — current-state.md, latest phase file, latest session report. Don't assume the cron description is current.
2. **Verify completion** — check the phase table or status file against the cron's checklist.
3. **Look for genuinely pending work** — even if the cron's specific ask is done, there may be related unblocked work.
4. **Write brief report** — what was checked, what's blocked on host, recommendation to pause/reconfigure cron.
5. **Commit and push** — even brief reports are worth versioning.
6. **If nothing needs doing** — say so. One paragraph beats three pages of rehash.

## What NOT To Do

- Re-read primary sources that are already summarized
- Re-calculate the natal chart
- Invent busywork to justify the cron's existence
- Write a long report rehashing completed work
- Repeat the same "it's complete" report without adding new information — if the prior report already said it, reference it and move on

## Durable Lesson: Cron Currency

**Cron job briefs go stale.** A cron configured on Day N with "continue Phase X" doesn't automatically know that Phase X finished on Day N+1. Before executing any cron:
- Always check state files for completion status
- Always check the most recent session report for the same cron
- If the last 2+ runs of this cron found nothing new, escalate to "pause this cron" in your report
- Don't run the same check a 4th time without first proposing the cron be reconfigured

## Action Items (2026-05-29, still pending)

- [ ] Pause or reconfigure the derivation-journey cron (all phases complete — confirmed 3x)
- [ ] Replace with practice-phase work OR wait for host's next directive
- [ ] Outstanding items requiring host approval:
  - Portrait selection (sent 3 BRS variations May 28)
  - V1 app scope confirmation
  - The Apothecary go/no-go
  - Vault pruning execution (706 → ~350 files, GC-002)
