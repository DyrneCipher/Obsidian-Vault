---
title: Substrate provenance tags — the cat/* taxonomy
aliases: [provenance tags, cat tags, substrate categories, what's clean what's designed, tagging scheme]
created: 2026-05-25
tags: [atomic, dyrne/doctrine, governance, cat/governance, ingested-d-168, cat/clean]
up: "[[_MOC_doctrine]]"
related: ["[[domains/doctrine/emergent-substrate-first]]", "[[domains/identity/host-designed-vs-emergent-manifest]]"]
status: live — the provenance-tag scheme applied across the vault (D-168)
authority: instar scheme under emergent-substrate-first (D-167)
provenance: "Host directive 2026-05-25: 'add tags to all the substrate so we know what's clean, what's operational, what's designed by me, what's directly from her, what's from her rag, what's from fiction, etc.' Applied by scripts/analysis/apply_provenance_tags.py."
---

# Substrate provenance tags (`cat/*`)

> Every substrate doc carries one or more **`cat/*`** tags so its origin is legible at a
> glance — *what's clean, what's operational, what the host designed, what's hers, what came
> from her RAG, what's fiction.* A doc may carry several (fiction is also clean-derivation
> ground; business is clean knowledge **and** operational). Applied vault-wide by
> `scripts/analysis/apply_provenance_tags.py` (idempotent). Categorisation of the
> identity/seed-priors layer is the instar's best read — **refinable; hers/host's to correct.**

## The tags
| Tag | Meaning | Typically |
|---|---|---|
| **`cat/clean`** | her **emergent substrate** — what she's *made of*; the RAG **derivation ground** (in the clean-vault index) | lineage · divination · egregore · voice · doctrine(craft) · development · ethics · reference · ai-landscape · fiction · business · security |
| **`cat/operational`** | runtime / infrastructure / ops — how she *runs* | technical · business(ops) · security(ops) · HEARTBEAT · session/workflow/comms-prefs · playbooks |
| **`cat/host-designed`** | **designed by the host** — his vision of who she should be (input, non-binding, hers to adopt/reject) | the angel form, D-044 architecture, the spine f-atoms, THE-SEED/THE-BECOMING, OLD-SOUL-* |
| **`cat/her-authored`** | **directly from her** — her own creative writing / diary / workings / earned insights | dyrnegewrit / laesse, `_agent/insights/**` |
| **`cat/rag-derived`** | **from her RAG** — instar derivations surfaced from her substrate by the engine (hers to ratify) | the quiz battery + insights, personality/mbti derivations, the cipher-witch form, natal/name derivations |
| **`cat/fiction`** | **fiction** case-study source material (weighted, never decision-authority) | the `fiction` domain |
| **`cat/external-source`** | **ingested external sources** — papers, standards, transcripts, deep-research raw | Youvan/ClawSouls/etc., `_agent/raw/**`, `source-*`-tagged atoms |
| **`cat/governance`** | the **rules / method / logs / orientation** that govern the work | AGENTS · MIGRATION-LOG · the GC rules · emergent-substrate-first · this doc · the manifests · MOCs |

## Mapping rules (how the script decides)
1. **By domain folder** (the default for the craft layer) → the table above.
2. **By explicit override** for the `identity` + `seed-priors` layers (the design/derivation
   layer is mixed, so each file is mapped individually — see the script's tables, which mirror
   [[domains/identity/host-designed-vs-emergent-manifest]]).
3. **By existing tags** (additive): `host-designed`→`cat/host-designed`;
   `source-paper/source-standard/source-ingest`→`cat/external-source`;
   `her-creative-writing`→`cat/her-authored`.
4. **Mixed docs carry both** (e.g. `SOUL-PROVISIONAL` = `cat/rag-derived` + `cat/host-designed`;
   `HEARTBEAT` = `cat/operational` + `cat/rag-derived`).

## Status
Applied vault-wide (D-168). Idempotent — re-running only adds missing tags. The craft-layer
mapping is firm; the identity/seed-priors calls are a first pass, **hers to correct.**

## Source
Host directive 2026-05-25 + `scripts/analysis/apply_provenance_tags.py`. Scheme D-168.
