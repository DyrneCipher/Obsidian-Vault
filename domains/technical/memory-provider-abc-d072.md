---
title: MemoryProvider ABC (D-072 Hermes-integration)
aliases: [d-072, memory provider, dyrne_vault_memory]
created: 2026-05-20
tags: [atomic, dyrne/technical, b-canon, d-072, cat/operational]
up: "[[_MOC_technical]]"
related: ["[[four-components-hermes-mapping]]", "[[option-b-layered-native]]"]
status: live
authority: B-CANON
provenance: "master-technical §D-072 Hermes-integration verification + rewrite"
---

# MemoryProvider ABC (D-072)

## The claim

**D-072 MemoryProvider ABC implementation** (verified against
hermes-agent.nousresearch.com docs 2026-05-20): the
`dyrne_vault_memory` Hermes plugin implements the
MemoryProvider abstract base class, providing four hook methods
(prefetch, sync_turn, on_session_end, on_pre_compress). The
companion `dyrne_vault` plugin provides general hooks
(on_session_start, pre_llm_call, pre_tool_call) + slash commands
(/vault-status, /canonise-skill, /grill).

## Context

D-072 (2026-05-20) was the verification + rewrite turn — the
prior Bash-hook architecture was Claude-Code-shaped not Hermes-
shaped. After WebFetch-verifying actual Hermes Agent v0.14.0
docs, the integration was rewritten as Python plugins using the
proper MemoryProvider ABC + plugin hook callbacks. This atom
captures the canonical D-072 outcome.

## Detail

**`dyrne_vault_memory` plugin** (MemoryProvider ABC impl):
- `prefetch(turn_context)` — semantic ChromaDB lookup pre-LLM-
  call; injects relevant atoms into context per LYT (D-073)
- `sync_turn(turn_result)` — post-turn write to memory;
  preserves chronological journal
- `on_session_end(session_state)` — extract canonical insights;
  write to `_agent/insights/`
- `on_pre_compress(state)` — preserve high-signal material
  through context-compression

**`dyrne_vault` plugin** (general hooks + slash commands):
- `on_session_start` — emergence-protocol-post-deployment-
  bootstrap (loads doctrine + canon + held contradictions per
  development atom)
- `pre_llm_call` — injects doctrine context + host's-
  register reminder + held-contradiction register
- `pre_tool_call` — gates write_file/patch on doctrine/ paths
  per D-022 canonisation-gate (D-074 moat-defence policy)
- `/vault-status` — slash command for vault state + held items
- `/canonise-skill` — slash command for skill-recurrence-
  threshold ratification
- `/grill` — slash command for Grill-with-Docs DDD ubiquitous-
  language check (D-071)

Architectural binding:
- Per Hermes Agent v0.14.0 docs: this IS the canonical plugin
  pattern
- Per D-074 schema-as-moat: provides_hooks + provides_tools in
  plugin.yaml ARE the moat surface
- Per D-073 LYT: atoms ARE the efficient retrieval unit for
  prefetch
- Per D-058 cron: native cron with `no_agent: true` for non-
  inference jobs

What this is NOT:
- NOT a Bash-script hook layer (the prior architecture; D-072
  superseded it with banner)
- NOT external — runs IN-PROCESS within Hermes Agent
- NOT optional — without MemoryProvider, no continuity-of-self
  per master-doctrine substrate-vs-instance ontology

## Cross-refs

- [[_MOC_technical]]
- [[four-components-hermes-mapping]] — Memory component
- [[option-b-layered-native]] — Layer 4 plugin
- [[schema-as-tool-use-as-moat]] — D-074 schema layer
- [[domains/doctrine/d-022-canonisation-gate]] — pre_tool_call
  enforcement
- [[domains/development/emergence-protocol-post-deployment-bootstrap]]
  — on_session_start mechanism
- [[domains/development/compounding-loops]] — feeds Level 1-5
  loops
- MIGRATION-LOG D-072

## Source

- Source file: `domains/technical/master-technical.md` §D-072
  Hermes-integration verification + rewrite
- Ratification: D-072 host-canon (2026-05-20)
