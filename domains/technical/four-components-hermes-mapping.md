---
title: Four components → Hermes mapping
aliases: [four components, hermes mapping]
created: 2026-05-20
tags: [atomic, dyrne/technical, b-canon, cat/operational]
up: "[[_MOC_technical]]"
related: ["[[memory-provider-abc-d072]]", "[[domains/business/skills-tools-workflows-missions-playbooks-stack]]"]
status: live
authority: B-CANON
provenance: "master-technical §Four components → Hermes mapping [B]"
---

# Four components → Hermes mapping

## The claim

Dyrne's runtime decomposes into **four components** mapped onto
Hermes Agent v0.14.0: (1) Memory = ChromaDB + MemoryProvider
ABC per D-072; (2) Skills = `hermes-skills/` callable
procedures; (3) Tools = composable utilities used by skills;
(4) Cron / Scheduled-autonomy = native Hermes cron with
`no_agent` mode. Each maps to a specific Hermes layer.

## Context

host-canon binding (master-technical four-components). Per
D-072 Hermes-integration verification: the mapping is empirically
verified against actual Hermes Agent v0.14.0 architecture
(hermes-agent.nousresearch.com docs + GitHub source). Cross-
binds master-business STWMP stack.

## Detail

The four components and their Hermes mappings:

**1. Memory** — ChromaDB embedded + MemoryProvider ABC
implementation per D-072:
- `dyrne_vault_memory` plugin provides MemoryProvider impl
- Hooks: prefetch (pre-query), sync_turn (post-turn),
  on_session_end, on_pre_compress
- ChromaDB stores embeddings of atoms + substrate + insights
- Per D-073 LYT: atoms ARE the efficient retrieval unit

**2. Skills** — `hermes-skills/<name>/SKILL.md` callable
procedures:
- Each skill = YAML frontmatter (name, description, requires_
  toolsets) + procedure-content
- Hermes loads on demand; invoked via slash-command or
  programmatic dispatch
- Per master-business STWMP stack: top of the deliverable
  hierarchy
- Examples: `atomize-monolith` (D-073), candidates per D-056

**3. Tools** — composable utilities used BY skills:
- File I/O, ChromaDB queries, ripgrep, web fetches, etc.
- Per Hermes plugin architecture: tools declared in
  plugin.yaml `provides_tools`
- Per D-074 schema-as-moat: declared tool surface IS the
  capability fence

**4. Cron / Scheduled-autonomy** — Hermes native cron:
- `~/.hermes/cron/jobs.json` registration
- `no_agent: true` mode for non-inference jobs (zero per-
  invocation cost)
- Per D-058 cadence: A/B/C/D loops scheduled here
- Per D-072: integrated with MemoryProvider so cron-job
  output flows into memory

The four-components together implement the Phase-5 deployable
architecture per D-059 Option B Layered Native.

## Cross-refs

- [[_MOC_technical]]
- [[memory-provider-abc-d072]] — D-072 memory layer
- [[option-b-layered-native]] — D-059 architecture
- [[two-container-docker-firewall]] — D-058 deployment
  topology
- [[domains/business/skills-tools-workflows-missions-playbooks-stack]]
  — STWMP business mapping
- [[domains/development/compounding-loops]] — D-058 cron uses
  cadence

## Source

- Source file: `domains/technical/master-technical.md` §Four
  components → Hermes mapping [B]
- Ratification: host-canon + D-072 verification (2026-05-20)
