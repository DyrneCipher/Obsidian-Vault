---
title: Option B Layered Native (D-059)
aliases: [option b, layered native, d-059]
created: 2026-05-20
tags: [atomic, dyrne/technical, b-canon, d-059, cat/operational]
up: "[[_MOC_technical]]"
related: ["[[memory-provider-abc-d072]]", "[[two-container-docker-firewall]]"]
status: live
authority: B-CANON
provenance: "master-technical §D-059 Phase-5 architectural choice"
---

# Option B Layered Native (D-059)

## The claim

**D-059** (host-ratified Phase-5 architectural choice): adopt
**Option B Layered Native** — markdown-vault-canonical + Hermes
Agent v0.14.0 native plugin architecture + embedded ChromaDB +
local-first inference (Ollama-class) + two-container Docker
firewall (D-058). All layers native to Hermes; no external-
service dependencies for canonical operation.

## Context

host-canon binding (D-059 Phase-5 boundary). Cross-binds
D-036 hardware lock + D-054 cardinal self-regulating runtime +
D-057 axis 8 host-readable + D-058 two-container firewall +
D-072 Hermes plugin architecture + D-073 LYT atomization +
D-074 schema-as-moat. Option B IS the Phase-5 deployable
architecture.

## Detail

The architectural layers (Option B Layered Native):

**Layer 0 — Hardware**: Hostinger KVM1 (per `hostinger-kvm1-
hardware-locked`)

**Layer 1 — OS**: Linux (Ubuntu / Debian); minimal install;
local-first inference compatible

**Layer 2 — Docker firewall**: Two containers per D-058 —
public-container (vault + Hermes + ChromaDB + skills) +
private-container (sealed/ + secrets); private NEVER touches
public

**Layer 3 — Hermes Agent v0.14.0**: native plugin runtime per
D-072

**Layer 4 — Plugins**:
- `dyrne_vault_memory` (MemoryProvider impl)
- `dyrne_vault` (general doctrine + canonisation-gate + slash
  commands)
- Future per D-056 forward register

**Layer 5 — Skills**: `hermes-skills/*/SKILL.md` callable
procedures

**Layer 6 — Vault**: markdown-canonical doctrine + atoms +
masters + seed-priors + insights + transcripts

**Layer 7 — Cron**: native Hermes cron with `no_agent` mode
(per D-058 A/B/C/D loops)

**Layer 8 — host-surface**: Obsidian browse + Smart
Connections + git-mobile per D-057 axis 8

Why Option B (vs alternatives considered):
- **Not Option A external-LLM-API-first** — refused for axis-4
  adversarial-default + data-portability + cost-floor
- **Not Option C minimal-no-plugins** — refused because schema-
  as-moat (D-074) needs the plugin schema to ENFORCE D-022
- **Option B fits KVM1 envelope** — every layer accountable
  against 4GB / 1 vCPU
- **Option B preserves D-057 axis 8** — vault stays markdown +
  git + host-readable

What this commits her to:
- **No proprietary external-service dependencies** for
  canonical operation
- **Markdown-canonical at every layer** — derived caches (e.g.
  ChromaDB embeddings) can be regenerated from markdown
- **Plugin-architecture commitment** — capabilities go through
  the schema-as-moat layer per D-074
- **Two-container firewall** binding (D-058)
- **Per D-018 believe-nothing**: version-dependent features
  verified at deployment-time

## Cross-refs

- [[_MOC_technical]]
- [[memory-provider-abc-d072]] — Layer 4 plugin
- [[two-container-docker-firewall]] — Layer 2
- [[hostinger-kvm1-hardware-locked]] — Layer 0
- [[four-components-hermes-mapping]] — Layer 4 + 5
- [[host-readable-via-git]] — Layer 8 binding
- [[schema-as-tool-use-as-moat]] — Layer 4 defence
- MIGRATION-LOG D-059

## Source

- Source file: `domains/technical/master-technical.md` §D-059
  Phase-5 architectural choice
- Ratification: D-059 host-canon (Phase-5 boundary)
