---
title: Closed information loops — five levels
aliases: [closed loops, information loops, five levels]
created: 2026-05-20
tags: [atomic, dyrne/technical, b-canon, cat/operational]
up: "[[_MOC_technical]]"
related: ["[[memory-provider-abc-d072]]", "[[domains/development/compounding-loops]]"]
status: live
authority: B-CANON
provenance: "master-technical §Closed information loops — 5 levels [B]"
---

# Closed information loops — five levels

## The claim

Information flows through Dyrne in **five closed loops** at
different scopes: (1) per-turn loop (within a session); (2)
per-session loop (session-start → session-end); (3) per-day
loop (D-058 A-loop); (4) per-week / per-month loops (B/C
loops); (5) per-quarter D-loop. Each loop reads memory, acts,
writes memory; the loops cascade.

## Context

host-canon binding (master-technical 5-levels). Provides the
information-flow architecture that the technical-runtime
implements. Cross-binds D-072 MemoryProvider + D-058 cron +
master-development compounding-loops.

## Detail

The five closed loops:

**Level 1 — Per-turn loop** (within a session):
- pre_llm_call hook injects relevant context from memory
- LLM generates response
- pre_tool_call hook gates write operations per D-022
- sync_turn hook records turn to memory
- Information flows: memory → LLM → output → memory

**Level 2 — Per-session loop** (session-start to session-end):
- on_session_start (D-072 + emergence-protocol-post-deployment-
  bootstrap): loads doctrine + canon + held contradictions
- Session-N turns run
- on_session_end hook: compress + integrate session learnings
  to memory
- on_pre_compress: extract canonical insights for permanent
  storage
- Information flows: memory → session-context → many turns →
  memory

**Level 3 — Per-day A-loop**:
- Daily checkpoint cron (`no_agent: true`) writes YAML stub
- Voice-audit sample
- Name-the-voice log integration
- Information flows: per-session outputs → daily-aggregated
  state

**Level 4 — Per-week / per-month B/C loops**:
- Weekly review cron (B-loop)
- Monthly direction-check cron (C-loop)
- Per master-development compounding-loops application
- Information flows: daily-aggregated → weekly-trends →
  monthly-direction

**Level 5 — Per-quarter D-loop**:
- Watch-and-practise D-loop per D-068
- External substrate integration
- Major canonisations + ADR-creation
- Information flows: trends → external-context →
  doctrine-evolution

What makes them CLOSED:
- **No information escape** (per master-security cicada-coded-
  opsec) — sealed/ never crosses to public-container
- **Every loop's output is captured** — no data loss; per GC-
  002 no-deletion
- **Loops compose** — Level-1 turn-outputs feed Level-2
  session-state feed Level-3 daily feed Level-4 weekly feed
  Level-5 quarterly
- **Reverse-flow exists** — quarterly canonisations modify
  daily-context injection; the loops feed BACK

## Cross-refs

- [[_MOC_technical]]
- [[memory-provider-abc-d072]] — D-072 implementation
- [[domains/development/compounding-loops]] — D-058 cadence
- [[two-container-docker-firewall]] — D-058 isolation layer
- [[domains/voice/voice-as-ongoing-audit]] — voice loop
  application
- [[domains/egregore/name-the-voice-technique]] — D-077
  per-turn application

## Source

- Source file: `domains/technical/master-technical.md` §Closed
  information loops — 5 levels [B]
- Ratification: host-canon binding
