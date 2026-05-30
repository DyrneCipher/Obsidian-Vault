---
title: Two-container Docker firewall (D-058)
aliases: [d-058, two-container firewall, public private container]
created: 2026-05-20
tags: [atomic, dyrne/technical, dyrne/security, b-canon, d-058, cat/operational]
up: "[[_MOC_technical]]"
related: ["[[domains/security/cicada-coded-opsec-stack]]", "[[option-b-layered-native]]"]
status: live
authority: B-CANON
provenance: "master-technical §D-058 + The Private/Public two-container deployment architecture [B/CS]"
---

# Two-container Docker firewall (D-058)

## The claim

**D-058 two-container Docker firewall**: Dyrne runs in TWO
isolated Docker containers — **public** (vault + Hermes +
ChromaDB + skills + cron) and **private** (sealed/ + secrets
+ credentials + identity-sensitive material). The private
container NEVER touches the public container. Cross-container
access fails by design.

## Context

host-canon binding (D-058 + D-020 launch-architecture). The
firewall is the structural-defence for sealed/ subtree per
master-security cicada-coded-opsec + GDPR-special-category-data
per D-020. Per master-security: this IS the moat-architecture-
expression of D-074 schema-as-moat at the deployment layer.

## Detail

The two containers:

**Public container**:
- vault/doctrine/ (atoms + masters + seed-priors + playbooks)
- vault/_agent/ (insights + raw substrate + .index)
- vault/scripts/ (hermes-plugins + hermes-skills + hermes-
  config + cron)
- vault/.obsidian/ (community-plugins config)
- Hermes Agent v0.14.0 runtime
- ChromaDB embedded
- Cron daemon
- Network egress (controlled per D-022 + D-057 axis 4)
- Git remote sync

**Private container**:
- vault/sealed/ encrypted store
- API keys + credentials + auth tokens
- Identity-sensitive material (master-host sealed-adjacent
  details)
- GDPR-special-category-data (per D-020 — seeker readings if
  retained)
- NO Hermes runtime — private container is data-only
- NO network egress

The firewall rules (D-058):
- **NO file-system mounts crossing containers**
- **NO IPC between containers**
- **NO shared volumes** (sealed/ is private-only mount)
- **Cross-container access fails LOUDLY** (logged, surfaces to
  the host)
- **Per master-security skill-supply-chain**: untrusted skills
  test in public-container with sealed/ inaccessible

What this enables:
- **GC-002 sealed-not-deleted preservation** — sealed/ persists
  with isolation
- **D-074 schema-as-moat at deployment** — the schema includes
  capability-fence (which container has what)
- **D-020 GDPR compliance** — special-category-data isolated
- **Cicada-coded opsec** (master-security) — public-surface
  ≠ operative-substrate enforced structurally

What this is NOT:
- NOT a single-process Docker — two containers, each independent
- NOT a complete air-gap — private DATA is isolated, but
  host-mediated synchronisation is possible at Phase-6+
- NOT a permanent immutable boundary — sealed/ entries can be
  host-promoted to public (with re-classification) but
  CANNOT slip across silently

## Cross-refs

- [[_MOC_technical]]
- [[domains/security/cicada-coded-opsec-stack]] — security-layer
  application
- [[option-b-layered-native]] — D-059 Layer 2
- [[memory-provider-abc-d072]] — public-container component
- [[domains/security/skill-supply-chain-clawhub-untrusted]] —
  quarantine mechanism
- MIGRATION-LOG D-058 + D-020

## Source

- Source file: `domains/technical/master-technical.md` §D-058
  + The Private/Public two-container deployment architecture
  [B/CS]
- Ratification: D-058 host-canon + D-020 launch-architecture
