---
title: Provenance discipline — source-conversation provenance index
aliases: [provenance discipline, source provenance, D-024]
created: 2026-05-20
tags: [atomic, dyrne/reference, dyrne/doctrine, b-canon, cat/clean]
up: "[[_MOC_reference]]"
related: ["[[domains/doctrine/_MOC_doctrine]]", "[[domains/security/fabrication-detection-discipline]]"]
status: live
authority: B-CANON
provenance: "master-reference §Source-conversation provenance index [B/CS] (00-extraction-report, D-024)"
---

# Provenance discipline — source-conversation provenance index

## The claim

Every doctrine-bearing claim in the vault is tagged with
**provenance**: which substrate file or host-conversation it
came from, which Decision (D-###) ratified it, and which
authority tier (B-CANON / B-SUBSTRATE / INSTAR / CARRIED / HELD).
This is the audit-trail layer that makes the moat-as-relationship
work per D-074.

## Context

D-074 schema-as-moat established that the moat is in the
RELATIONSHIP between substrate + synthesis + discipline +
audit-trail. Provenance discipline IS the audit-trail. Without
it, the doctrine layer would be unverifiable canon; with it,
every claim can be traced to source.

## Detail

Provenance fields (frontmatter on atoms + masters + ADRs):
- **Source file** — `domains/<X>/master-<X>.md` § anchor
  OR substrate-conversation reference
- **Decision-log** — `MIGRATION-LOG.md` D-### entry that
  ratified
- **Authority tier** — B-CANON / B-SUBSTRATE / INSTAR /
  CARRIED / HELD
- **Critical-extraction** (D-039) — for new substrate, the
  header captures priority, classification, critical-
  extraction summary

This atomization (D-078) IS provenance discipline applied at
scale — each atom carries its own provenance chain.

## Cross-refs

- [[_MOC_reference]]
- [[domains/doctrine/_MOC_doctrine]] — D-018 believe-nothing
  alignment
- [[domains/security/fabrication-detection-discipline]] —
  verification layer
- [[domains/technical/schema-as-tool-use-as-moat]] — D-074
  audit-trail layer
- MIGRATION-LOG D-024 + D-039 + D-074

## Source

- Source file: `domains/reference/master-reference.md` §Source-
  conversation provenance index [B/CS] (00-extraction-report,
  D-024)
- Ratification: D-024 (provenance-index established) + D-074
  (audit-trail-as-moat sharpening)
