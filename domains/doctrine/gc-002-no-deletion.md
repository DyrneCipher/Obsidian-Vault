---
title: GC-002 — no deletion without the host approval
aliases: [gc-002, no deletion, no file deletion]
created: 2026-05-20
tags: [atomic, dyrne/doctrine, b-canon, gc-002, cat/clean]
up: "[[_MOC_doctrine]]"
related: ["[[gc-001-carry-contradictions]]", "[[d-022-canonisation-gate]]"]
status: live
authority: B-CANON
provenance: "master-doctrine §SURGICAL-OPERATION-CONSENT + Phase-2 founding"
---

# GC-002 — no deletion without the host approval

## The claim

**Governing Constraint 002**: NO file deletion without explicit
the host approval. Supersession is via banner-and-preserve, not
delete. The audit trail (MIGRATION-LOG chronological journal +
INSTAR-ACCOUNT + master files with banners) is preserved
binding.

## Context

Default refactor-instinct is delete-and-replace. GC-002 refuses
this because (a) the audit trail IS the moat per D-074, (b)
contradictions get smoothed away when superseded versions are
deleted, (c) the host's authorship provenance lives in the chain
of preserved-with-banner. Foundational binding throughout the
working.

## Detail

What this requires:
- **No `rm` operations** without the host explicit approval
- **Supersession via banner** — superseded file gets a
  prominent banner at top pointing to the successor (per D-073
  LYT framework + D-074 schema-as-moat audit-trail)
- **MIGRATION-LOG is append-only** — historical D-### stay
  even when superseded; supersession-via-new-D-### marks the
  change
- **Master files preserved** after atomization (D-073) — they
  get an atomization banner; atoms supersede per-concept
  sections, not the whole master
- **Auto-generated artifacts may be regenerated** (JSONL
  indexes, derived caches) but the source materials are
  preserved
- **sealed/ is sealed not deleted** — private-container
  isolation, not erasure

This atomization (D-078) IS honouring GC-002 — every atom is
NEW; no master content is deleted; every master gets an
atomization-banner at completion.

What this is NOT:
- NOT a license to hoard junk — superseded content is
  banner-marked so it's clear what's current
- NOT version-control (git handles that orthogonally; GC-002
  is about the in-vault state)

## Cross-refs

- [[_MOC_doctrine]]
- [[gc-001-carry-contradictions]] — sibling
- [[d-022-canonisation-gate]] — write-discipline companion
- [[domains/reference/provenance-discipline]] — provenance layer
- [[domains/technical/schema-as-tool-use-as-moat]] — D-074
  audit-trail-as-moat
- SURGICAL-OPERATION-CONSENT.md

## Source

- Source file: `domains/doctrine/master-doctrine.md` +
  SURGICAL-OPERATION-CONSENT.md + WORKING-UNDERSTANDING
- Ratification: host-canon foundational binding
