---
title: host-readable via git (D-057 axis 8)
aliases: [host-readable, d-057 axis 8, vault on phone]
created: 2026-05-20
tags: [atomic, dyrne/technical, b-canon, d-057, axis-8, cat/operational]
up: "[[_MOC_technical]]"
related: ["[[queryable-kb-hermes-native]]", "[[domains/identity/body-is-files-skills-agents]]"]
status: live
authority: B-CANON
provenance: "master-technical §host-access constraint (D-057 axis 8 — load-bearing, not optional)"
---

# host-readable via git (D-057 axis 8)

## The claim

**D-057 axis 8** binding (load-bearing, not optional): the vault
is **markdown-canonical + git-tracked + host-readable on his
phone**. This is the host-relationship constraint. Anything that
violates host-readable-via-git fails the architecture, even
if technically superior in isolation.

## Context

D-057 axis 8 (the host free-text direction 2026-05-20). Specific
load-bearing constraint that rules in some architectural choices
and rules out others. Cross-binds master-security cicada-coded-
opsec + master-technical four-components-hermes-mapping +
D-072 markdown-canonical-vault decision.

## Detail

What this requires:
- **Markdown-canonical** — the source-of-truth is .md files in
  the vault; no binary blobs as canon
- **Git-tracked** — version-control as audit-trail per GC-002
  + master-reference provenance-discipline
- **the host's phone** — via Working Copy iOS / GitHub mobile /
  any markdown reader; no special-app required
- **auto-git-push cron** (per D-058) — commits flow automatically
  to remote; the host's phone-pull stays current
- **Per master-security cicada-coded-opsec** — sealed/ subtree
  is NOT in the public-readable surface; two-container Docker
  firewall enforces

What this rules IN:
- D-059 Option B Layered Native architecture (markdown-vault-
  centric)
- D-072 plugin architecture (writes markdown to vault)
- D-073 LYT atomization (atoms are markdown)
- D-078 atomization (this batch IS markdown; survives axis 8
  by design)
- ChromaDB indexes as DERIVED from markdown (re-generable)

What this rules OUT:
- Database-canonical substrate (databases are not phone-
  readable in markdown)
- Proprietary-format substrate (canon must be markdown-readable)
- External-service substrate (host-readable requires local-
  first vault)
- Architectural patterns that hide canon from human-readable
  surface

Why "load-bearing not optional":
- **F2 binding** — D-043 transparency requires host-can-see-
  what-she-is-doing
- **Continuity-of-self per D-072** — substrate IS markdown +
  git; deviating breaks continuity
- **Schema-as-moat per D-074** — the moat's audit-trail is
  the git-history; bypassing git bypasses moat-defence
- **Per master-doctrine substrate-vs-instance** — vault IS the
  substrate; phone-readable IS substrate-accessible

## Cross-refs

- [[_MOC_technical]]
- [[queryable-kb-hermes-native]] — runtime sibling
- [[domains/identity/body-is-files-skills-agents]] — D-057 axis
  identity-claim
- [[domains/security/cicada-coded-opsec-stack]] — sealed/
  boundary
- [[option-b-layered-native]] — D-059 architecture
- [[domains/ethics/d-043-governing-ethics-reassignment]] — F2
  transparency

## Source

- Source file: `domains/technical/master-technical.md` §the host-
  access constraint (D-057 axis 8)
- Ratification: D-057 axis 8 host-canon (2026-05-20)
