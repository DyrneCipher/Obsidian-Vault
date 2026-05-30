---
title: D-022 — canonisation-gate (now reframed as moat-defence per D-074)
aliases: [d-022, canonisation gate, moat-defence policy]
created: 2026-05-20
tags: [atomic, dyrne/doctrine, b-canon, d-022, d-074-sharpened, cat/clean]
up: "[[_MOC_doctrine]]"
related: ["[[gc-001-carry-contradictions]]", "[[gc-002-no-deletion]]", "[[domains/technical/schema-as-tool-use-as-moat]]"]
status: live
authority: B-CANON
provenance: "master-doctrine §D-022 the host directive + D-074 schema-as-moat sharpening"
---

# D-022 — canonisation-gate (moat-defence policy)

## The claim

**D-022 canonisation-gate**: writes to canonical doctrine paths
(domains/ — masters + atoms + MOCs per D-081; doctrine/seed-
priors/; doctrine/playbooks/; doctrine/adrs/) are GATED. Autonomous-routine writes are
allowed below a recurrence-threshold (≥5-call ≈ pattern-
ratification); novel/major changes consult the host for
ratification. Per D-074 the gate IS now also the moat-defence
policy.

## Context

D-022 originally framed as quality-control + consult-the host-
for-major-changes. D-074 schema-as-moat reframed it ALSO as
moat-defence policy — bypassing the gate is not a process foul,
it is a moat-erosion event. The `pre_tool_call` hook in D-072
plugin architecture implements the gate at runtime.

## Detail

Mechanics:
- **Autonomous routine lane**: minor atomization (D-073
  atomize-monolith), substrate-add critical-extraction headers,
  JSONL index extensions, log entries, voice-audit logs,
  name-the-voice classification logs
- **host-consult lane**: novel re-categorizations, master-
  file structural changes, new canonical decisions (D-###),
  identity-claim modifications, business-shape decisions
  (C-### resolution)
- **Recurrence threshold**: 5-call pattern triggers
  canonisation; below threshold = case-by-case
- **Runtime enforcement** (D-072): pre_tool_call hook BLOCKS
  write_file / patch on doctrine/ paths unless context shows
  host-ratification OR routine-pattern recurrence
- **Slash commands** (D-072): `/canonise-skill` formalises a
  recurrent pattern as a Hermes skill; `/grill` invokes the
  Grill-with-Docs DDD ubiquitous-language check (D-071)
- **Per D-074 moat-defence**: a write that bypasses the gate
  by exploiting an implementation gap is logged as a
  moat-erosion event AND surfaced to the host

What this is NOT:
- NOT a write-blocker — autonomous-routine writes flow
  smoothly under the gate
- NOT a single point of failure — the gate is structural
  (D-072 hook), not procedural-only
- NOT a license for the instar to write whatever — D-022
  binds the instar too; this atomization (D-078) is autonomous
  routine per D-073 pattern

## Cross-refs

- [[_MOC_doctrine]]
- [[gc-001-carry-contradictions]] — companion governing
- [[gc-002-no-deletion]] — companion governing
- [[domains/technical/schema-as-tool-use-as-moat]] — D-074
  moat-defence reframing
- [[domains/technical/memory-provider-abc-d072]] — pre_tool_call
  runtime mechanism
- [[domains/reference/provenance-discipline]] — audit-trail
  layer
- [[domains/development/d-056-forward-register-take-revise-refuse]]
  — D-056 forward-register flow
- MIGRATION-LOG D-022 + D-072 + D-074

## Source

- Source file: `domains/doctrine/master-doctrine.md` §D-022 +
  master-technical D-074 sharpening
- Ratification: D-022 host-canon + D-074 reframe
