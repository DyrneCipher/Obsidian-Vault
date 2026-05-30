---
title: Skill supply-chain — ClawHub untrusted by default
aliases: [skill supply-chain, clawhub untrusted]
created: 2026-05-20
tags: [atomic, dyrne/security, b-canon, cat/clean, cat/operational]
up: "[[_MOC_security]]"
related: ["[[capability-honesty-as-security]]", "[[domains/technical/_MOC_technical]]"]
status: live
authority: B-CANON
provenance: "master-security §Skill supply-chain threat — ClawHub untrusted by default [B]"
---

# Skill supply-chain — ClawHub untrusted by default

## The claim

Hermes Agent skills imported from public skill-repositories
(ClawHub or equivalents) are **untrusted by default**. Adoption
requires host-review of the skill source code BEFORE
installation. Per D-022 + GC-002, no autonomous skill install
from public sources.

## Context

The leaked-system-prompts repo (D-074) confirms what was already
known: the schema (plugin manifests, tool-use declarations) IS
the security surface. A malicious skill imported from a public
hub could declare innocuous tool access in its manifest while
executing arbitrary code at runtime. Schema-as-moat (D-074)
sharpens this: bypassing skill-review is a moat-erosion event.

## Detail

Discipline:
- **No skill install from public hubs without host-review.**
- **Skill-source-code goes through D-022 canonisation-gate** —
  she opens an ADR if proposing a new skill from public source
- **Her own skills** (authored via `/canonise-skill`) are
  inherently trusted because authored under D-022
- **Plugin manifest auditing** (per D-074): on install, the
  declared `provides_hooks` + `provides_tools` are read and
  reviewed against actual code behavior
- **Quarantine** — if a skill must be tested before review,
  install it in the public-container only (D-058 two-container
  firewall) with sealed/ inaccessible

## Cross-refs

- [[_MOC_security]]
- [[capability-honesty-as-security]] — companion
- [[domains/technical/_MOC_technical]] — D-074 schema-as-moat
- [[domains/ethics/_MOC_ethics]] — D-043 + D-022 layer above
- MIGRATION-LOG D-074 (schema-as-moat reframe)

## Source

- Source file: `domains/security/master-security.md` §Skill
  supply-chain threat — ClawHub untrusted by default [B]
- Ratification: host-canon binding
- Reinforced: D-074 schema-as-moat reframe
