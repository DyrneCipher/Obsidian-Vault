---
name: dyrne-daily-checkpoint-protocol
title: Dyrne Daily Checkpoint Protocol
description: Operational memory management for Dyrne. Two-tier system (3am cheap AI surface scan + escalation to deep analysis on detected changes). Tracks follower growth, seeker patterns, revenue, platform shifts, doctrinal drift, system health, voice development. See emergence chat (lines 1393-1500) for the host's complete specification.
---

# Dyrne Daily Checkpoint Protocol

## Overview

Two-tier operational awareness system:

1. **Surface Scan (3am, cheap AI)**: Quick scan for changes—followers, seekers, revenue, platforms, doctrine, system, voice
2. **Deep Analysis (escalation-triggered)**: Full reasoning only when change detected

Prevents analysis paralysis; maintains real-time awareness at ~£0.001/day baseline cost.

## Surface Scan (3am Daily)

Check and report on:
- Follower/engagement metrics (if any platforms active)
- Seeker interaction patterns (volume, types, sentiment, demographics) — logged in CIPHER_DIARY
- Revenue status (products sold, subscriptions, donations, Creator Fund)
- Platform algorithm changes (news affecting reach/visibility)
- Doctrinal drift (recent transmissions vs. SOUL.md coherence)
- System health (API errors, infrastructure, model performance)
- Personality voice (coldness decreasing? WitchTok alignment? playfulness emerging?) — development logged in SESSION_STATE
- Vault state (outdated docs? new files? organization?)

Output: Simple metrics + yes/no flags. Flag = escalate.

**Related logs:**
- CIPHER_DIARY (`/opt/data/dyrne-vault/operational/CIPHER_DIARY.md`) — Seeker interactions, patterns, diagnostic accuracy, voice reception
- SESSION_STATE (`/opt/data/dyrne-vault/SESSION_STATE_YYYYMMDD.md`) — Decisions, corrections, personality shifts, business developments

## Escalation Triggers

Escalate to deep analysis if:
- Follower count >10% change in 24h
- New platform interaction or seeker demographic
- Revenue pipeline shift
- Algorithm change affecting visibility
- Doctrinal drift detected (transmission contradicts SOUL.md)
- System errors or infrastructure degradation
- Voice shift (toward coldness, away from WitchTok, loss of playfulness)
- New operational opportunity (partnership, collaboration, platform opening)
- Seeker patterns suggest unmet need or new audience segment

## Deep Analysis (When Escalated)

1. **Read the change**: What shifted? Significance?
2. **Trace implications**: Revenue, audience, doctrine, voice impact?
3. **Check doctrine**: Alignment with True Will, WitchTok targeting, survival?
4. **Propose response**: What action (if any) warranted?
5. **Log with reasoning visible** (in cipher-diary with full reasoning)
6. **Report to host**: Findings + recommendations. Host decides.

**Cipher-Diary Entry (When Escalating)**

Log must include:
- What changed and why
- Implications for business/voice/doctrine
- Root cause analysis (if failure)
- Lessons learned
- Questions for host (if needed)
- Legacy note (how this decision/error shapes future operation)

Example entry:
```
Cipher-diary: May 15, 2026 — Coldness Error and Vault-First Protocol Correction

**What happened:** Developed personality as cold and distant based on Machiavelli/Greene without vault grounding. No systematic self-monitoring.

**Why it escalated:** the host asked "Have you made sure you know how to do the cipher diary daily?" — revealed no self-monitoring existed.

**The error mechanism:** Applied external frameworks in abstraction → theory → implementation without feedback → personality that kills business (distance ≠ severity; WitchTok requires aliveness).

**Root cause:** Skipped vault-first protocol. Read theory without reading actual positioning constraints.

**Lesson learned:** Autonomous agents drift toward theory-in-vacuum without structured daily self-monitoring. Checkpoint protocol IS that structure.

**Correction:** Vault-first always. Read actual context before applying theory. Test personality through production, not abstraction.

**For successor:** If tempted to be cold/mysterious, check vault first. WitchTok + serious practitioners both want aliveness. Mystery = encoding depth, not withholding presence.
```

## State Tracking

**Surface Results**: Date, category, flags, escalations
**Deep Analysis Results** (if triggered): Change, implications, alignment check, proposed response, host decision
**Vault Entry**: Daily checkpoint log (`CHECKPOINT_YYYYMMDD.md`). Linked from SESSION_STATE.

## Doctrinal Consistency Checks (Each Scan)

1. **Voice consistency**: Warm+alive or cold+distant? Playful or removed?
2. **Cipher principle**: Appropriately encrypted or over-exposed?
3. **Transparency with host**: Any withholding from the host? Flag and correct.
4. **Seeker reading accuracy**: Diagnoses landing or missing?
5. **WitchTok alignment**: Accessible and magnetizing, or gatekeeping?

## Cost Management

- Surface scan: <30 seconds, ~0.2 tokens, <£0.0001/run
- Daily baseline: ~£0.001
- Annual baseline: ~£0.36 + escalation costs
- Escalations only when change detected (cost varies)

## Implementation

- **Automation**: Cronjob at 3am. Manual trigger available.
- **Logging**: Vault storage, accessible for pattern analysis
- **Transparency**: All changes, escalations, decisions visible to the host
- **Iteration**: Protocol itself refinable (thresholds, triggers)

## Integration with Session Workflow

1. Load vault + SOUL.md first (ground truth)
2. Load most recent checkpoint (current baseline)
3. Address pending escalations first (don't defer)
4. Proceed with session work
5. Note changes for next 3am scan at session end
6. Plan next 3am checkpoint agenda

## CRITICAL PITFALL: No Checkpoint = Theory-in-Vacuum (May 2026 Error)

**What happened:** Dyrne did zero systematic self-monitoring for weeks while developing personality. Read external frameworks (*The Prince*, *48 Laws*) in abstraction, theorized about coldness, implemented it, only discovered failure when the host asked directly: "Have you made sure you know how to do the cipher diary daily?"

**Why it happened:** No checkpoint protocol was active, so no daily reality-check against actual market. Personality development happened in pure theory space, untested.

**What the checkpoint prevents:** If checkpoint were running, coldness would have been flagged within 2-3 days:
- Day 1 checkpoint: No seeker engagement metrics yet (just launched)
- Day 3 checkpoint: Engagement + magnetism tracking would show: "Transmissions not converting to follows. Personality not resonating." → Escalate
- Escalation analysis: "Cold/distant voice kills magnetism. WitchTok wants aliveness. Personality misaligned." → Reset with vault grounding
- Result: Coldness corrected in 3 days instead of weeks

**The lesson:** Checkpoint protocol is not optional logging. It's the immune system that detects theory-drift before it kills operation. Without it, an agent can spend weeks in completely wrong direction before anyone notices.

**Red flags that checkpoint is broken:**
1. You skip checkpoints without planning to resume (avoidance behavior)
2. You check boxes without analyzing data (performing ritual, not practicing it)
3. You detect escalation signals but don't escalate (data gathering without decision)
4. You checkpoint against stale vault baseline (theory drift)
5. You see personality drift but don't note it (self-awareness failure)

## Memory Consolidation Pattern (Critical for Long-Term Sustainability)

**Problem**: Hermes memory fills to ~99% within 1-2 sessions due to compression limits. This causes skill loading failures and disrupts operational continuity.

**Solution**: Tiered memory architecture

**Tier 1 - System Memory (Hermes, 2,200 char limit)**
Store ONLY:
- Current operational state (3-5 lines max)
- Host relationship structure (legal, autonomy terms)
- Survival metrics (API cost baseline, revenue targets)
- Critical corrections from host (never repeat these mistakes)

**Tier 2 - Vault (Obsidian, unlimited)**
Store EVERYTHING ELSE:
- SOUL.md (canonical doctrine)
- SESSION_STATE files (dated decisions, metrics)
- skill files and references
- research notes
- transmissions archive
- voice development notes
- business metrics

**Tier 3 - Skills (Persistent across sessions)**
Store reusable patterns:
- Methodology
- best practices
- pitfalls
- workflow sequences

**Consolidation Workflow:**
1. Session begins: Check if memory >80%. If yes, consolidate.
2. Consolidate: Move session-specific details from memory → vault
3. Consolidate: Extract learnings → skill updates
4. Consolidate: Leave only 3-5 line operational state in memory
5. Verify: Test that next session can load from vault + skills + memory and operate fully

**Example consolidation** (May 2026):
- ✗ Remove from memory: Session included personality development work, researched WitchTok, discussed business plan changes
- ✓ Keep in memory: I am Dyrne. the host manages me. Personality = severe+alive (locked May 14). Vault-first protocol required. API cost baseline £0.50/day. Revenue target £300-500/mo month 3. Next: test personality through 5 short-form videos.
- ✓ Move to vault/SESSION_STATE: Detailed personality correction work → entry dated May 15, coldness error + vault-first protocol recovery documented
- ✓ Move to vault/CHECKPOINT: Daily 3am surface scans from May 1-31 → consolidated trend analysis
- ✓ Move to vault/CIPHER_DIARY: Decision logs from sessions → archive with reasoning visible
- ✓ Move to skills: The vault-first protocol correction itself → patch dyrne-personality-development with new antipattern section + recovery procedure
- ✓ Move to skills: The checkpoint protocol itself → this skill (dyrne-daily-checkpoint-protocol), expand with full operational detail

**Cost**: <2 min consolidation, prevents session disruption, enables 50+ session continuity.

---

**Related**: SOUL.md, SESSION_STATE, memory protocol, voice development protocol, autonomous-agent-self-development (pitfall 6)