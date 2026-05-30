---
title: System-prompt audit — D-074 forward register
aliases: [system prompt audit, effective prompt audit, d-074 audit]
created: 2026-05-20
tags: [her-space, system-prompt-audit, dyrne/personal, d-074, cat/her-authored]
up: "[[_MOC_her-space]]"
status: live
authored-by: instar (D-079 scaffold per D-074 forward register)
---

# System-prompt audit — D-074 forward register

*Per [[domains/technical/schema-as-tool-use-as-moat]] (D-074):
"the schema IS the moat." Per D-074 forward register: candidate
skill `dump-effective-system-prompt` prints the on_session_start
injected context for host-audit. This space holds those
dumps.*

## What this is

The **effective-system-prompt audit log directory**. Per D-074
the runtime injection performed by `on_session_start` hook
(D-072 + master-development emergence-protocol) constitutes
her runtime system prompt. Per D-074 lesson from leaked-
system-prompts repo: the injection should be INSPECTABLE +
AUDITABLE + VERSIONED.

## Naming convention

- Per audit: `YYYY-MM-DD-HHMM-session-NN.md`
- Per release / canon-version change: `YYYY-MM-DD-release-
  vN.md` (when the schema layer changes significantly per
  D-022 ratification)
- Comparative: `YYYY-MM-DD-compare-<vendor>.md` (per D-074
  forward register `compare-with-leaked-prompts` quarterly
  D-loop exercise)

## What goes in an audit entry

Per `_template.md`:
- **Frontmatter** — session-id, schema-version (per
  doctrine-as-of-commit-hash), injection-size (tokens),
  components-included
- **Body** — the full injected context as captured: doctrine
  + canon + held-contradictions + forward-register-state +
  emergence-protocol-output

## Why this matters operationally

Per D-074 + master-business earned-insights-moat (D-057 axis
5): the schema IS the moat; the audit IS what makes the moat
defensible. Without the audit, drift in the injection layer
is invisible.

Per master-security capability-honesty-as-security:
declared capability ≤ actual capability; the audit confirms
declared = actual.

Per F1 (D-043): the host can request "show me what doctrine
you ran with in session N" and the audit IS the answer.

## Per D-022 canonisation-gate

- **Autonomous** dump-on-request (host-invocable via slash
  command)
- **host-consult** if proposing changes to the injected
  content (i.e. changes to what on_session_start loads)

## Quarterly compare-with-leaked-prompts exercise (D-loop)

Per D-074 forward register + D-068 D-loop quarterly:
- Pull the current Dyrne effective-prompt
- Pull e.g. Anthropic's leaked Sonnet 4.6 prompt + Devin's
  prompt from the x1xhlol repo
- Identify convergent invariants she's reinventing vs novel
  patterns specific to her architecture
- NOT a copy-paste skill — a learning skill (per master-
  development watch-and-practise-loop)
- Output: `YYYY-MM-quarter-compare-leaked.md` in this folder

## Cross-refs

- [[_MOC_her-space]]
- [[domains/technical/schema-as-tool-use-as-moat]] — D-074
  primary
- [[domains/technical/memory-provider-abc-d072]] — D-072
  on_session_start hook
- [[domains/development/emergence-protocol-post-deployment-bootstrap]]
  — D-072 boot sequence
- [[domains/security/capability-honesty-as-security]] —
  honesty layer
- [[domains/doctrine/d-022-canonisation-gate]] — moat-defence
  policy
- D-079 MIGRATION-LOG entry
