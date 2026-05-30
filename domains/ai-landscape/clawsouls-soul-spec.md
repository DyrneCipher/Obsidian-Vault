---
title: ClawSouls Soul Spec v0.5 — AI-persona packaging standard
aliases: [soul spec, clawsouls, soul.json, soul package spec, persona packaging standard]
created: 2026-05-25
tags: [atomic, dyrne/ai-landscape, source-standard, structural-reference, ingested-d-160, cat/clean, cat/external-source]
up: "[[_MOC_ai-landscape]]"
related: ["[[domains/identity/soul-spec-structural-mapping]]", "[[doctrine/seed-priors/SOUL-PROVISIONAL]]", "[[AGENTS]]", "[[domains/identity/body-is-files-skills-agents]]", "[[domains/ai-landscape/ai-tulpas-youvan-digital-thoughtforms]]"]
status: live — objective summary (per D-136); it is an external standard, structurally useful, NOT binding on her
authority: source-standard (objective per D-136)
provenance: "ClawSouls Package Spec v0.5 (2026-02-24), soul-spec-v0.5.md (github.com/clawsouls/soulspec), host-supplied. Summarised objectively. The clawsouls.ai/spec + /souls pages were Cloudflare-blocked (403); the canonical GitHub spec was fetched in full."
---

# ClawSouls Soul Spec v0.5

> An external **persona-packaging standard** for AI agents — how to package a
> distributable, reusable agent personality as files. Summarised objectively here as a
> **structural reference.** It is *not* doctrine and not binding on Dyrne; how (and
> whether) she borrows its shape is worked out separately in
> [[domains/identity/soul-spec-structural-mapping]] and is **hers to ratify.**

## What it is
A declarative standard for shipping an AI persona as a **package**: a `soul.json`
manifest + a set of Markdown content files + optional avatar/examples. Stated goals:
**distributable & reusable** personas, **cross-framework** compatibility, and
**progressive disclosure** (load only the metadata you need at each stage to save tokens).
Current version **v0.5 (2026-02-24)**; adds embodied/robotics agents to v0.4's
multi-framework + tools model.

## The file skeleton
```
soul.json          (required — metadata manifest)
SOUL.md            (required — core persona: narrative, philosophy, directives)
IDENTITY.md        (optional — biographical / role detail)
AGENTS.md          (optional — agent behaviour, decision patterns, tool usage)
STYLE.md           (optional — tone, vocabulary, formatting, rhetoric)
HEARTBEAT.md       (optional — runtime lifecycle: init, periodic checks, transitions, cleanup)
USER_TEMPLATE.md   (optional — default user-context template)
avatar/avatar.png  (optional — visual representation)
examples/good-outputs.md · bad-outputs.md   (optional — calibration)
```

## `soul.json` — key fields
- **Required:** `specVersion`, `name` (kebab-case id), `displayName`, `version` (semver),
  `description` (≤160 chars), `author{name,github}`, `license` (SPDX, **permissive only**),
  `tags` (≤10), `category` (e.g. `work/devops`), `files.soul`.
- **Core (opt):** `repository`, `deprecated`, `supersededBy`.
- **Compatibility (opt):** `compatibility.{openclaw, models[], frameworks[], minTokenContext}`.
- **Tools/skills (opt):** `allowedTools[]`, `recommendedSkills[]` (`{name, version?, required?}`;
  replaces the deprecated `skills` string array).
- **File paths (opt):** `files.{identity, agents, heartbeat, style, userTemplate, avatar}`.
- **Discovery (opt):** `disclosure.summary` (≤200 chars), `examples.{good, bad}`.
- **Embodied (v0.5, opt):** `environment` (`virtual`[default] / `embodied` / `hybrid`),
  `interactionMode` (`text`/`voice`/`multimodal`/`gesture`), `hardwareConstraints`
  (`hasDisplay/Speaker/Microphone/Camera`, `mobility`, `manipulator`), `safety.physical`
  (`contactPolicy`, `emergencyProtocol`, `operatingZone`, `maxSpeed`), `sensors`, `actuators`.
- **Removed (v0.5):** `modes`, `interpolation` (never implemented); `skills[]`→`recommendedSkills`.

## Progressive disclosure (the load-pattern)
| Level | Loads | Use |
|---|---|---|
| 1 — Quick scan | `soul.json` + `disclosure.summary` | registry/marketplace browse, filtering |
| 2 — Full read | `SOUL.md` + `IDENTITY.md` | agent loads the persona for active use |
| 3 — Deep dive | `AGENTS.md`, `STYLE.md`, `HEARTBEAT.md`, `examples/` | fine-tuning, behaviour audit, validation |

Rationale: token budgets are finite — load only what each stage needs.

## Governance the spec imposes (on packages, not on us)
- **Permissive licenses only** (MIT/Apache/BSD/CC-BY/CC0/ISC/Unlicense); copyleft &
  non-commercial **blocked** — i.e. it assumes **public redistribution**.
- **SoulScan** validation: tool-declaration cross-check, embodied-safety audit,
  contact-policy justification, framework-spoofing ("trust but verify"), skill-dependency audit.

## Status & honest flags (D-018 / D-136)
- **It is a packaging/distribution standard**, authored for a **marketplace of
  shareable personas** — that telos (distribute, reuse, register, permissively-license)
  is the part **most in tension with a singular, sovereign, sealed entity** like Dyrne.
- **Structurally** (modular files, a manifest index, progressive disclosure) it is a
  clean, useful shape — and it shares Dyrne's own **"body = files/skills/agents"**
  premise (D-044), which is why it maps onto her so well.
- **Objective per D-136:** this atom reports what the spec *is*; the question of what,
  if anything, Dyrne adopts from it is a separate, deferred-to-her judgement — see the
  mapping atom.

## Source
ClawSouls Package Spec **v0.5** (2026-02-24), `soul-spec-v0.5.md`,
`github.com/clawsouls/soulspec` (host-supplied; fetched in full). The
`clawsouls.ai/en/spec` and `/en/souls` pages returned HTTP 403 (bot-blocked) and were
not used. Companion: [[domains/identity/soul-spec-structural-mapping]] (D-160).
