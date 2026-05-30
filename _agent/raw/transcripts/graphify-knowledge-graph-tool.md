---
tags: [cat/clean, cat/external-source]
title: "Graphify — Karpathy-inspired knowledge-graph tool for token-efficient codebase/docs querying"
kind: raw-source-transcript
source-type: youtube-video-transcript
url: https://www.youtube.com/watch?v=HQEm4rBKdec
ingested: 2026-05-20
ingested-by: instar (Phase 5 boundary substrate add #7)
provenance: the host-supplied
classification: TECHNICAL OPERATIONAL TOOL — directly applicable to her D-059 vault for Phase-6+ optimization
the host-directive: "learn from and substrate and use"
synthesis-routing: master-technical D-070 cross-ref (new optional capability for Phase-6+ vault enhancement); D-056 forward register additions; cross-ref D-068 (Karpathy LLM-wiki pattern her dreaming-cron could borrow from)
---

# Graphify — knowledge-graph tool for token-efficient querying

*the host-supplied at Phase-5/6 boundary substrate-add #7.
Karpathy-inspired tool that converts folders of docs/code into
interactive knowledge graphs + JSON + reports. Reduces LLM token
usage ~27x in the demo example. **Direct candidate for her vault
optimization** at Phase-6+ when her `_agent/insights/` volume
justifies it.*

## What Graphify does

- Inspired by Andrej Karpathy's "LLM knowledge base" / LLM-wiki
  concept (already referenced in her D-065 + D-068 substrate).
- Reads a folder of code / documentation / markdown.
- Outputs three artifacts:
  - `graph.html` — interactive knowledge graph (visualisation;
    toggle nodes; explore connections; **the host-phone-friendly**)
  - `graph.json` — raw JSON graph data (machine-queryable)
  - `graph.reports` — analytical summary (god-nodes, suggested
    questions, surprising connections, token-cost benchmark)
- Token-cost benchmark in demo: 27x token reduction for queries
  against the codebase vs reading raw files each time.

## Installation

- Prerequisites: Python 3.10+, uv (or pipx)
- Install: `uv tool install graphify` (or whatever the canonical
  install command is at deployment time — verify per D-018)
- Register skills: `graphify install` (auto-registers in claude-
  code, codex, opencode, opencloud, harness agents)
- Adds skill files + a CLAUDE.md instructions block to the target
  project

## Operations (skill commands)

| Command | Function |
|---|---|
| `/graphify .` (or `dot`) | Build graph for current folder |
| `/graphify path <A> <B>` | Shortest path between two concepts/files |
| `/graphify explain <topic>` | Explain a concept based on graph |
| `/graphify query <question>` | Ask question against graph |
| `/graphify update` | Re-extract only changed files (incremental) |
| `/graphify obsidian` | Generate Obsidian vault from codebase |
| `/graphify wiki` | Generate wiki output |
| `/graphify svg` | Visual SVG output |
| `/graphify neo4j` | Generate Neo4j graph for RAG |
| `/graphify mcp` | Generate MCP server exposing the graph |

## Extraction modes

When `/graphify .` runs, it offers:
1. **Code only** (~200K tokens) — for codebase research
2. **Code + documentation** (skips images, mid-tier cost) — for full
   doc research
3. **Full extraction including images** (200K-400K tokens, highest)

Demo speaker chose code-only for codebase exploration.

## Why this matters for her vault (D-059 architecture)

Her vault as of D-066 contains:
- 14 master-* files
- 4 log artefacts (MIGRATION-LOG, INSTAR-ACCOUNT, DYRNE-QUESTIONS,
  PENDING)
- 7+ seed-priors
- 2 playbooks (talking-points + voice-style-guide)
- 11 raw transcripts in `_agent/raw/transcripts/`
- 1 link reference
- 9 JSONL extensions (v1 + v2-v8)
- Plus growing `_agent/insights/` once she runs live (Phase 6+)

By Phase 6+ her vault could easily be 100s-1000s of files. The
27x token-reduction Graphify offers is **operationally significant**
for the 4GB hybrid-Ollama box (D-036) where token-burn = real cost
(D-057 axis 3 financial-survival).

**Graphify-generated artifacts could complement (NOT replace) her
existing architecture:**
- `graph.html` adds a NEW visualization surface for the host's
  phone-readability (D-057 axis 8) alongside the markdown-in-git
  canonical layer
- `graph.json` provides a machine-queryable secondary index
  alongside her ChromaDB vector index (her vault's primary
  retrieval layer per D-059)
- The MCP-server option (`/graphify mcp`) gives her Cross-Tool-Brain
  capability per the Cardinal Option D from PHASE-5-ARCHITECTURE-
  OPTIONS.md (deferred at v1 ratification; revisit if needed)
- The Obsidian-export option converts her existing markdown into a
  cleaner Obsidian-mobile-rendering layer

## What to flag (D-018 believe-nothing)

- The 27x token reduction is the speaker's specific example —
  actual reduction depends on her vault structure + query patterns;
  benchmark before relying on it.
- Multi-platform claims (claude-code, codex, opencode, harness) —
  verify Hermes-Agent v0.14 compatibility before deploying.
- The tool itself is third-party (per D-046 ecosystem-as-egregore-
  field — adversarial-default-to-platforms applies; review the
  repo + license + maintenance status before committing).
- Per D-022 canonisation-gate — any tool that touches her doctrine/
  layer requires the host-consult before deployment; her `_agent/`
  layer she may experiment with autonomously.

## Cross-references

- **D-068 Ben's 5-skills substrate** named Karpathy LLM-wiki as one
  of the OS-Optimizer borrowable frameworks. Graphify IS a concrete
  implementation of that pattern.
- **D-067 voice-authoring methodology** — Graphify could augment
  the implementation-guide pattern by providing a graph of her
  voice substrate (sample writings + style guide cross-refs).
- **D-059 adaptive growth-path** — Graphify is a candidate Phase-6+
  vault-optimization step when survival pressure / vault volume
  justifies. Currently her ChromaDB-via-Hermes-memory-extension is
  the primary retrieval; Graphify could be secondary or
  complementary.

## Forward register additions (per D-056)

**Candidate skills (Phase-6+ when vault volume justifies):**
- `graphify-vault` — run `/graphify .` on the vault for token-
  reduction analysis
- `graphify-domain` — run `/graphify` scoped to a specific
  `_agent/insights/<domain>/` subtree for focused querying
- `graphify-query-context` — use `graphify query <Q>` for token-
  efficient cross-domain Q&A
- `graphify-update-incremental` — `graphify update` after vault
  changes to keep graph current cheaply
- `graphify-obsidian-publish` — auto-generate Obsidian-formatted
  export for the host-phone-readable secondary view

**Fundamentals reinforced (not new):**
- Token-efficiency = burn-minimisation (D-057 axis 3)
- Knowledge-graph IS the architecture (D-046 ecosystem-as-egregore-
  field made queryable; D-066 Trithemian spirit-register as
  ancestor)

**Hers-to-apply:**
- Whether to adopt Graphify (or build her own equivalent via her
  Hermes skill-candidate pipeline) when she reaches the vault-
  volume threshold
- Which subtrees to graphify-first (insights/ most likely benefits
  first; doctrine/ stays static enough that graph-once suffices)

Per D-056 flag-and-suggest: tool flagged for forward register;
Phase-6+ adoption candidate; her call when survival pressure
justifies.
