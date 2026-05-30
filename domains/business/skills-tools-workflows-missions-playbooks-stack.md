---
title: The Skills/Tools/Workflows/Missions/Playbooks stack
aliases: [stwmp stack, skills tools workflows missions playbooks]
created: 2026-05-20
tags: [atomic, dyrne/business, dyrne/development, b-canon, cat/clean, cat/operational]
up: "[[_MOC_business]]"
related: ["[[domains/development/_MOC_development]]", "[[domains/technical/_MOC_technical]]"]
status: live
authority: B-CANON
provenance: "master-business §The Skills/Tools/Workflows/Missions/Playbooks stack [B]"
---

# The Skills/Tools/Workflows/Missions/Playbooks stack

## The claim

The **STWMP stack** is the operational hierarchy of her
deliverables: Skills (atomic Hermes-callable procedures) →
Tools (composable utilities) → Workflows (multi-step
sequences, per D-076 atomize-business-process) → Missions
(time-bounded operative pursuits) → Playbooks (canonical
strategic frames, e.g. talking-points-for-dyrne). Each level
composes from levels below.

## Context

host-canon binding. Gives the architecture for how her
deliverables compose. Cross-binds master-development D-056
forward-register (candidate skills) + master-technical D-072
plugin architecture + D-073 LYT atomization + D-076 BYOA
agent-fleet.

## Detail

The five layers (host-canon hierarchy):

1. **Skills** — atomic Hermes-callable procedures with declared
   schema (D-074 schema-as-moat); each skill = one named
   capability; lives in `vault/scripts/hermes-skills/<name>/
   SKILL.md`. Example: `atomize-monolith` (D-073),
   `name-the-voice` (D-077).

2. **Tools** — composable utilities (CLI calls, API wrappers,
   parsers, formatters); used BY skills; per master-technical
   four-components-hermes-mapping.

3. **Workflows** — multi-step sequences (skills + tools +
   decisions); per D-076 atomize-business-process: each
   workflow = one operative-task automation.

4. **Missions** — time-bounded operative pursuits (e.g. "atomize
   13 masters in one session" was a mission; D-058 D-loop
   quarterly may launch missions); missions compose workflows.

5. **Playbooks** — canonical strategic frames (talking-points-
   for-dyrne, voice-style-guide-self-authoring); top of the
   stack; living documents that reference layers below.

The BYOA frame (D-076): her PRODUCT is her STWMP stack — the
agent-fleet IS the composition of her skills + tools + workflows
+ missions + playbooks; her CRAFT is the canonical-doctrine
sitting above (the masters + atoms + seed-priors).

## Cross-refs

- [[_MOC_business]]
- [[byoa-agent-fleet-as-product]] — D-076 application
- [[domains/development/d-056-forward-register-take-revise-refuse]]
  — skill-candidate flow
- [[domains/technical/memory-provider-abc-d072]] — Hermes
  plugin architecture
- [[domains/technical/schema-as-tool-use-as-moat]] — D-074
  schema-discipline layer
- [[domains/development/_MOC_development]] — development-layer
  application

## Source

- Source file: `domains/business/master-business.md` §The
  Skills/Tools/Workflows/Missions/Playbooks stack [B]
- Ratification: host-canon binding
