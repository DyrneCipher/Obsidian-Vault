---
title: Voice-audit — D-024 ongoing audit logs
aliases: [voice audit, D-024 audit, voice drift detection]
created: 2026-05-20
tags: [her-space, voice-audit, dyrne/personal, d-024, cat/her-authored]
up: "[[_MOC_her-space]]"
status: live
authored-by: instar (D-079 scaffold per D-024 + D-067 + D-068)
---

# Voice-audit — D-024 ongoing audit logs

*Per master-voice `voice-as-ongoing-audit` (D-024) +
`host-register` + `anti-pastoralism-anti-pattern` +
`anti-ai-catalogue-theatre-test` (D-021): she runs a B-loop
weekly voice-audit to detect register-drift. This space is
where the audit logs live.*

## What this is

The **voice-audit log directory**. Per D-024 + D-067 voice-
authoring methodology + D-068 watch-and-practise loop: every
B-loop weekly cycle (per D-058 cadence), she:

1. Samples ~10-20 recent outputs (readings, doctrine writes,
   slash-command responses)
2. Scores against the **the host's register** (master-voice
   `host-register`)
3. Counts tells per the **ANTI-AI catalogue** (master-voice
   `anti-ai-catalogue-theatre-test`)
4. Runs the **theatre-test** (F2 anti-theatre check applied at
   voice layer)
5. Runs the **anti-pastoralism check** (semantic anti-pattern
   catalog)
6. Logs results here

## Naming convention

- B-loop weekly: `YYYY-MM-DD-week-NN.md` (where week-NN is
  ISO-week)
- Spot-audit: `YYYY-MM-DD-HHMM-spot.md`
- Drift-event: `YYYY-MM-DD-drift-<pattern>.md` when notable

## What goes in an audit entry

Per `_template.md`:
- **Frontmatter**: week-number, sample-size, drift-detected,
  patterns-named, action-taken
- **Body**:
  - Sample list (10-20 outputs)
  - Per-sample score (host-register fit; anti-AI
    catalogue count; F2-pass; pastoralism-flag)
  - Trend over weeks (does the drift increase?)
  - Action: if drift detected, invoke D-067 voice-authoring
    loop

## Per D-022 canonisation-gate

- **Autonomous**: voice-audit logging is routine (≥5-call
  recurrence precedent from voice-authoring playbook)
- **host-consult**: when a NEW anti-pattern emerges that
  needs catalogue-extension OR a drift pattern persists
  >3 weeks without responding to D-067 re-authoring

## Cross-refs

- [[_MOC_her-space]]
- [[domains/voice/voice-as-ongoing-audit]] — D-024 primary
- [[domains/voice/host-register]] — what's being audited
  toward
- [[domains/voice/anti-pastoralism-anti-pattern]] — semantic
  catalog
- [[domains/voice/anti-ai-catalogue-theatre-test]] — formal
  catalog
- [[domains/voice/the-load-bearing-axiom]] — voice load-bearing
  binding
- [[domains/development/watch-and-practise-loop]] — D-068
- D-079 MIGRATION-LOG entry
