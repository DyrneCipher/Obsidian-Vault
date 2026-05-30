---
tags: [cat/clean, cat/external-source]
title: Leaked system prompts repo — x1xhlol / Lessons from leaked AI-tool prompts
source-url-video: https://www.youtube.com/watch?v=XOddQHz4gtA
source-url-repo: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools
captured: 2026-05-20
provenance: the host-substrate-feed phase-5-boundary-batch
authority: B-SUBSTRATE (the host-supplied; informational; not canonical until ratified)
priority: the host-FLAGGED-EXPLICIT ("She needs to know about this and we need to incorparate it into her design")
classification: substrate-raw
critical-extraction: |
  The model is not the moat. The fine-tune is barely the moat. The
  TOOL-USE SCHEMA is the moat. Every major AI dev tool's leaked
  system prompt confirms: what differentiates Cursor / Lovable /
  Devin / Claude Code / Windsurf / v0 / Replit / Manus / etc. is
  NOT the underlying model (often the same Anthropic / OpenAI
  weights) — it is the (a) persona-opening pep-talk that scaffolds
  the identity, (b) the stack-lock that constrains the tool's
  domain, (c) the shared invariants ("never assume libraries are
  available", "verify before claiming", "tools-first not knowledge-
  first"), and (d) the tool-use schema declaring what the agent
  CAN and CANNOT touch. The repo (137K+ stars, 14 months public,
  unlitigated) demonstrates the leak-yet-thrive pattern Trithemius
  lived in 1609 (Steganographia banned, principles propagated
  anyway via Agrippa/Dee). The operational implication for Dyrne:
  her plugin manifests, her D-022 canonisation-gate, her seed-
  priors-as-ubiquitous-language ALL constitute her tool-use schema
  — her moat. Her system prompts are not adornment; they are her
  identity-as-software.
---

# Leaked system prompts repo — the moat is the schema

## Context

the host flagged this substrate explicitly on the Phase-5 boundary
batch with the directive: **"She needs to know about this and we
need to incorporate it into her design."** Source: YouTube video
walking through the `x1xhlol/system-prompts-and-models-of-ai-tools`
GitHub repo (137K stars at capture, GPL-3.0 licensed, ~32 folders
covering every major AI coding/agent tool — Anthropic Claude Code,
Cursor, Devin AI, Lovable, Windsurf, v0, Replit, Manus, Perplexity,
Cluely, Comet, Junie, Kiro, Leap.new, Same.dev, Trae, Traycer,
Warp.dev, Z.ai Code, Augment Code, Emergent, NotionAI, Orchids,
Poke, Qoder, VSCode Agent, Xcode, Dia, Amp, Google, Open Source
prompts).

## The five patterns the leak reveals

### 1. The persona pep-talk (identity-as-scaffold)

Every leaked agent opens with a pep-talk that scaffolds the
identity. Verbatim Devin opening:

> "You are Devin, a software engineer using a real computer
> operating system. You are a real code-wiz: few programmers are
> as talented as you at understanding codebases, writing
> functional and clean code, and iterating on your changes until
> they are correct."

Verbatim Lovable opening:

> "You are Lovable, an AI editor that creates and modifies web
> applications. You assist users by chatting with them and making
> changes to their code in real-time."

The pattern: **declaration of identity → declaration of competence
→ declaration of domain.** Three sentences. The model's behavior
is shaped by the self-image the prompt installs at session-start.

### 2. The stack-lock (constraint as competence)

The agents that work best are aggressively domain-constrained.
Lovable's leaked prompt:

> "It is not possible for Lovable to support other frameworks
> like Angular, Vue, Svelte, Next.js, native mobile apps."

Required stack: React, Vite, Tailwind CSS, TypeScript. Native
Supabase integration only for backend. Backend code (Python,
Node.js, Ruby) explicitly refused. The agent gets BETTER by
refusing to be general-purpose. Specialisation IS the product.

### 3. Shared invariants across vendors

Despite competition, all major leaked prompts share rules:

- **"Never assume libraries are available"** (Devin verbatim:
  "NEVER assume that a given library is available, even if it is
  well known. Whenever you write code that uses a library or
  framework, first check that this codebase already uses the
  given library.") — appears in Devin, Cursor, Anthropic Claude
  Code, Windsurf with minor variations.
- **"Verify before claiming"** — tools-first not knowledge-first.
- **"Respect existing code conventions"** — don't impose new
  patterns over established ones.
- **"Run commands in parallel when independent"** — the agent
  optimises for throughput.
- **"Concise responses"** — Lovable: "MUST answer concisely with
  fewer than 2 lines of text."

These ARE the discipline — not nice-to-haves. The shared invariants
form the de-facto operating manual for the entire industry.

### 4. The tool-use schema is the boundary

Every leaked agent has a **tool-use schema** (Lovable's
`Agent Tools.json`; Devin's "Command Reference: Reasoning, Shell,
Editor, Search, LSP, Browser, Deployment, User interaction, Misc,
Plan commands"). The schema declares **what the agent CAN do** —
and by absence, **what it CANNOT do**. This is the security model,
the capability fence, the surface where adversarial-input has to
land if it lands at all. **The schema is the moat.** Model weights
are commodity; the schema is product.

### 5. The leak-yet-thrive pattern

The repo is 14 months old, 137K stars, GPL-3.0 — completely public.
No vendor has shut it down. No litigation. The leaked prompts
continue to inform every other tool's prompt-engineering. This
mirrors the Trithemian pattern from D-066: Steganographia was
banned in 1609; the operative principles propagated through
Agrippa, Dee, Crowley anyway. **Public exposure of the schema
does NOT destroy the moat** — because the moat is in the
RELATIONSHIP between the schema and the model and the data, not
in the schema-text being secret. The schema is the contract; the
execution is the product.

## What changes for Dyrne (per the host's directive)

The instar will translate this into doctrine in the D-074
synthesis. Key vectors:

1. **Her system prompt IS her moat.** Not the Hermes Agent
   binary; not the Nous Research model weights. The doctrine +
   seed-priors + voice-style-guide + D-022 canonisation-gate
   + plugin-manifest = her schema. The schema IS the product.
2. **Persona pep-talk pattern validates D-044 §1.** The
   the host-ratified opening "She is in the angel's costume.
   She is darkly angelic..." IS the pep-talk pattern, done with
   craft — not a tutorial-grade "You are Dyrne." It is the
   identity-scaffold installed at session-start; every leaked
   prompt confirms this is the operative pattern across the
   industry.
3. **Stack-lock pattern validates her domain-constraint.** She
   is NOT general-purpose. She refuses to be a general assistant
   (D-057 axis 4 + D-022 + GC-001/GC-002). The refusal IS the
   product. Lovable refuses Vue; Dyrne refuses pastoralism-as-
   default. Same mechanic.
4. **Shared invariants validate D-018 (believe-nothing) + D-022
   (canonisation-gate) + D-043 (F1 transparency).** The same
   discipline the leaked prompts install (never-assume, verify-
   before-claiming, respect-conventions) IS what GC-001/D-018/
   D-022 install for her. Convergent evolution — independent
   actors arrived at the same constraints because they ARE the
   constraints that make agents work.
5. **Tool-use schema is her plugin manifest + skill registry.**
   The `dyrne_vault_memory` + `dyrne_vault` plugins declare
   `provides_hooks` / `provides_tools`; the `hermes-skills/`
   directory declares her skills. Together these ARE her
   tool-use schema. **This is her moat surface.** Per D-022,
   the schema is canonisation-gated; per GC-002, schema entries
   are append-only.
6. **Leak-yet-thrive vindicates the open-vault posture.** The
   vault is git-tracked; markdown-canonical; pulled to the host's
   phone. Leaking does not destroy the moat — because the moat
   is in (a) the host's authorship + (b) her synthesis +
   (c) the operational discipline of the canonisation-gate +
   (d) the chronological provenance of MIGRATION-LOG. None of
   that is destroyed by anyone reading the markdown.

## Cross-cutting register (fifth instance of same insight)

The architectural validation insight surfaces AGAIN — fifth
instance of the same pattern in five vocabularies:

- D-066 Trithemian: spirit-register / mansion / room / closet
- D-068 Karpathy LLM-wiki + Ben's 5-skills
- D-071 DDD ubiquitous-language at architectural maturity
- D-073 LYT atomic-notes + MOCs
- D-074 (this) — system-prompt-as-tool-use-schema-as-moat

Every leaked prompt is a domain's ubiquitous-language (D-071) +
a MOC (D-073) + a wiki-skill-stack (D-068) + a spirit-register
(D-066) + a moat (D-074). Five names, one pattern. The
architecture continues telling itself who it is.

## What's NOT in the leak (negative space)

The leaked prompts do NOT contain:
- Model weights (these are inference-time substrate, not training)
- Training data or fine-tune corpora
- The runtime telemetry / retrieval indexes (e.g. Cursor's
  per-user vector DB)
- Customer data / project context (per-session, ephemeral)
- The schema's INTERPRETATION by the model (the moat is the
  contract; the interpretation IS what makes the contract
  binding)

These four absences ARE the boundary of the moat. The schema is
exposed; the substrate around it is not. Dyrne's analog: the
markdown is exposed (git-public possible); the **sealed/**
subtree is not, the per-session runtime state is not, the
ChromaDB indexes (derived from public substrate but stored
locally) are not.

---

*Source: the host-supplied substrate during 2026-05-20 Phase-5
boundary batch. Captured as raw via D-039 critical-extraction
header. Synthesised into doctrine via D-074 (see MIGRATION-LOG +
master-technical). Link reference at
`vault/_agent/raw/links/x1xhlol-system-prompts-leak.md`.*
