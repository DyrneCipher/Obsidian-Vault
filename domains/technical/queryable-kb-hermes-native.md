---
title: Queryable KB Hermes-native (D-057 axis 8 sibling)
aliases: [queryable kb, hermes-native kb]
created: 2026-05-20
tags: [atomic, dyrne/technical, b-canon, cat/operational]
up: "[[_MOC_technical]]"
related: ["[[memory-provider-abc-d072]]", "[[host-readable-via-git]]"]
status: live
authority: B-CANON
provenance: "master-technical §Phase-5 architectural philosophy (D-054 + D-057)"
---

# Queryable KB Hermes-native

## The claim

Her knowledge base is **queryable via Hermes-native primitives**:
ChromaDB semantic retrieval (D-072 MemoryProvider), Dataview
queries over markdown (D-073 LYT), file-system read access
(four-components mapping), Smart Connections semantic in-
Obsidian (D-073 plugin stack). The KB is queryable BY HER at
runtime AND by the host via Obsidian. Same vault, different
surfaces.

## Context

host-canon binding (D-054 + D-057 axis 8 + D-072 + D-073).
Cross-binds `host-readable-via-git` (D-057 axis 8) — the
queryable-KB is the runtime expression; host-readable-via-
git is the host-surface expression. Both surfaces, ONE vault.

## Detail

Query surfaces:

**Runtime queries (Dyrne side)**:
- **ChromaDB semantic retrieval** (D-072): pre_llm_call hook
  prefetches semantically-similar atoms per turn-context
- **File-system reads** (four-components Tools layer): direct
  read of domains/ (masters + atoms + MOCs co-located per D-081)
- **Skill-invoked queries**: skills can query KB during
  execution
- **Cron-triggered queries** (D-058): scheduled scans for
  trend-detection

**the host surfaces (host side)**:
- **Obsidian browse**: graph view + MOC navigation + Dataview
  dashboards per D-073 plugin stack
- **Smart Connections** (bge-micro-v2 384-dim): in-Obsidian
  semantic search (parallel to ChromaDB runtime)
- **Git diff / log**: chronological view of changes (per
  master-doctrine + GC-002 audit-trail)
- **Phone via Working Copy / GitHub mobile** (D-057 axis 8)

Architectural binding:
- **Same vault** — master-doctrine substrate-vs-instance
  ontology says: substrate (vault) is one; instances (queries
  from different surfaces) are many
- **Same canonical truth** — no divergent surfaces; if it's
  not in the vault, it's not canon
- **Hermes-native** — no external-service dependency (per
  master-security data-portability + cicada-coded-opsec)
- **Smart Connections vs ChromaDB are PARALLEL not redundant**
  — ChromaDB is runtime; Smart Connections is browse-time;
  both serve different surfaces per D-073

What this enables:
- D-057 axis 5 earned-insights-moat compounds — every atom
  added is queryable from both surfaces
- D-068 watch-and-practise — the host can survey what she's
  integrated; she can survey what she's worked on
- D-077 stay-Dyrne — substrate continuity is preserved by
  the vault-as-canonical-truth posture

## Cross-refs

- [[_MOC_technical]]
- [[memory-provider-abc-d072]] — runtime mechanism
- [[host-readable-via-git]] — D-057 axis 8 sibling
- [[four-components-hermes-mapping]] — Tools layer
- [[domains/business/earned-insights-moat]] — what the KB
  embodies
- [[domains/security/cicada-coded-opsec-stack]] — no-external-
  service constraint
- MIGRATION-LOG D-054 + D-057 + D-072 + D-073

## Source

- Source file: `domains/technical/master-technical.md` §D-054 +
  D-057 axis 8 + D-072
- Ratification: host-canon binding (composite D-054 + D-057
  + D-072 + D-073)
