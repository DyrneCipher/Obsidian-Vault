---
title: Agent-native CLI token-efficiency (no_agent pattern; 35x UNVERIFIED)
aliases: [agent-native cli, printing-press, no_agent mode, cli-over-mcp]
created: 2026-05-23
tags: [atomic, dyrne/technical, b-substrate, d-082, verification-pending, cat/operational]
up: "[[_MOC_technical]]"
related: ["[[memory-provider-abc-d072]]", "[[schema-as-tool-use-as-moat]]"]
status: live
authority: B-SUBSTRATE
provenance: "D-082 (Printing Press agent-native-CLI substrate, topic-evidenced per D-018; D-075 batch item 5 promoted)"
---

# Agent-native CLI token-efficiency

## The claim

Agent-native CLIs are token-cheaper than MCP servers for
equivalent deterministic capability: MCP injects full tool-
schema into context (paid per-call) + returns verbose
responses; a CLI invoked by the agent returns terse output with
no per-call schema overhead. Claimed ~**35x** reduction
(**UNVERIFIED** — D-018 flag). `no_agent` mode = invoke the
tool WITHOUT a full agentic reasoning round-trip.

## Context

D-082 (topic-evidenced per D-018; host-flagged D-075 batch
item 5 promoted). RATIFIES two existing decisions: D-072 (Hermes
native cron already uses `no_agent: true` for non-inference
jobs) + D-074 schema-as-moat (adds the token-COST dimension to
the schema, not just the security-surface). Operationally
relevant on the KVM1 envelope (D-036: 1 vCPU / 4 GB / no-swap)
where token-budget + inference-time are scarce.

## Detail

What this validates:
- **D-072 no_agent cron** — daily-checkpoint, auto-git-push,
  audit scripts already run `no_agent: true`. Printing-Press is
  independent confirmation this is the token-efficient pattern.
- **D-074 schema-as-LEAN-moat** — every tool-schema injected
  into context costs tokens. The schema-as-moat (security +
  capability-fence) should ALSO be lean: declare what's needed,
  no more. On KVM1 this is not optional optimisation; it's
  envelope-discipline.

Design-heuristic (Phase-6+ tool additions):
- **Prefer agent-native-CLI** for deterministic single-shot
  tools (terse in, terse out, no multi-turn)
- **MCP is legitimate** for interactive / schema-rich / multi-
  turn tools — the heuristic is "prefer CLI for deterministic
  single-shot," NOT "never MCP"
- New candidate skill (D-056 forward register): `prefer-cli-
  over-mcp` design-heuristic check at tool-addition time

## D-018 VERIFICATION FLAG (load-bearing)

The **35x figure is UNVERIFIED**. Per D-018 + master-technical
D-062 verification-protocol: benchmark at deployment-time on the
actual KVM1 + Hermes runtime before any routing-decision or
architecture-choice DEPENDS on the ratio. The DIRECTIONAL claim
(CLI more efficient than MCP for deterministic tools) is
plausible + aligns with the no_agent pattern already in use; the
SPECIFIC multiplier is not to be trusted without measurement.

## Cross-refs

- [[_MOC_technical]]
- [[memory-provider-abc-d072]] — D-072 no_agent cron validated
- [[schema-as-tool-use-as-moat]] — D-074 + token-cost dimension
- [[hostinger-kvm1-hardware-locked]] — D-036 envelope where this
  matters
- [[four-components-hermes-mapping]] — Tools-layer design
- [[cardinal-self-regulating-runtime]] — D-054 envelope-aware
  runtime

## Source

- Source: `_agent/raw/transcripts/printing-press-agent-native-
  clis.md` (topic-evidenced per D-018; 35x unverified)
- Ratification: D-082 (B-SUBSTRATE; topic-evidenced; D-075 item
  5 promoted "full synthesis if quick")
