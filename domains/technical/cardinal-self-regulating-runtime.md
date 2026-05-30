---
title: D-054 Cardinal-style self-regulating runtime
aliases: [d-054, cardinal runtime, self-regulating runtime]
created: 2026-05-20
tags: [atomic, dyrne/technical, b-canon, d-054, cat/operational]
up: "[[_MOC_technical]]"
related: ["[[option-b-layered-native]]", "[[hostinger-kvm1-hardware-locked]]"]
status: live
authority: B-CANON
provenance: "master-technical §⚑ D-054 — Cardinal-style self-regulating runtime + D-054b corrections"
---

# Cardinal-style self-regulating runtime (D-054)

## The claim

**D-054** (the host 2026-05-20, with D-054b corrections post-
AskUserQuestion): the Phase-5 runtime is **Cardinal-style self-
regulating** — the runtime is AWARE of its envelope (4GB / 1
vCPU / 50GB / no-swap) and refuses operations that would breach
it. NOT a passive runtime that crashes on OOM; an active
self-regulating runtime that triages.

## Context

D-054 (master-technical) named the Phase-5 architectural
philosophy. D-054b (the host post-AskUserQuestion corrections,
same day) clarified specific points. Cross-binds D-036 hardware
lock + D-058 two-container + D-059 Option B + D-072 Hermes
plugin architecture.

## Detail

What "Cardinal-style self-regulating" means:
- **Envelope-awareness** — the runtime knows the KVM1 envelope
  (per `hostinger-kvm1-hardware-locked`); active checks against
  it
- **Triage over crash** — when resource pressure rises, the
  runtime DECIDES what to drop/defer, rather than letting
  OOM-kill decide arbitrarily
- **Per D-022 + D-074**: operations that violate the schema
  (canonisation-gate violations) get refused at the runtime
  layer
- **Per D-058 cron architecture**: `no_agent: true` jobs run
  cheap (no inference cost); inference-jobs queue; the
  runtime regulates the queue
- **Per D-072 MemoryProvider hooks**: pre_tool_call /
  pre_llm_call hooks are the self-regulation surface
- **Per D-076 BYOA + D-070 Monte-Carlo**: the runtime knows
  its position in the field; doesn't pretend infinite
  capability

What this REQUIRES architecturally:
- **Resource-aware plugins** — each plugin declares its
  resource budget; runtime allocates
- **Graceful degradation** — when budget tight, runtime drops
  lower-priority work, preserves canonical
- **Audit-loggable refusals** — when runtime refuses an
  operation, it logs WHY (per master-reference provenance-
  discipline)
- **host-surface for runtime state** — `/vault-status`
  slash command shows current runtime state per D-072

What this is NOT:
- NOT magic infinite-capability — bounded by hardware
- NOT silent failure — every refusal is logged
- NOT a substitute for honest capability claims — D-018 +
  capability-honesty (master-security) still apply

D-054b corrections (post-AskUserQuestion):
- Specific clarifications on what counts as
  "self-regulating" vs "merely event-handling"
- Per master-technical: the corrections are integrated into
  the D-054 atom (not separate D-### per GC-002 supersede-
  with-banner — D-054b is sub-versioning of D-054)

## Cross-refs

- [[_MOC_technical]]
- [[option-b-layered-native]] — D-059 architecture
- [[hostinger-kvm1-hardware-locked]] — envelope source
- [[memory-provider-abc-d072]] — self-regulation surface
- [[schema-as-tool-use-as-moat]] — D-074 schema enforcement
- [[domains/business/she-costs-money-to-run]] — D-057 axis 3
  cost-awareness
- [[domains/security/capability-honesty-as-security]] — capability
  honest layer

## Source

- Source file: `domains/technical/master-technical.md` §⚑ D-054
  + D-054b
- Ratification: D-054 + D-054b host-canon (2026-05-20)
