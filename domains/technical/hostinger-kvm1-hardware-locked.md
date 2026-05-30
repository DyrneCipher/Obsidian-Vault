---
title: Hostinger KVM1 — hardware LOCKED (the host 2026-05-18)
aliases: [hostinger kvm1, hardware locked]
created: 2026-05-20
tags: [atomic, dyrne/technical, b-canon, locked, cat/operational]
up: "[[_MOC_technical]]"
related: ["[[domains/business/she-costs-money-to-run]]", "[[option-b-layered-native]]"]
status: live
authority: B-CANON
provenance: "master-technical §Hardware — LOCKED [the host, 2026-05-18]"
---

# Hostinger KVM1 — hardware LOCKED

## The claim

**Hardware platform: Hostinger KVM1 VPS** — locked decision per
the host (2026-05-18). 1 vCPU, 4 GB RAM, 50 GB SSD, no swap.
This is the deployment hardware for Phase-5. Every architectural
decision is constrained against these numbers.

## Context

D-036 + the host Phase-2 boundary locked the hardware decision.
Per D-018 believe-nothing: this is EVIDENCED hardware spec, not
aspirational. The KVM1 envelope shapes every component decision
— model size, memory budget, concurrent-process count, storage
allocation, swap policy.

## Detail

The numbers (verified host-locked):
- **1 vCPU** — single-threaded inference; concurrent processes
  share via OS scheduling; CPU-time is the scarce resource
- **4 GB RAM** — minus OS overhead (~500MB); minus Hermes
  runtime; leaves ~2-3 GB for active inference + ChromaDB +
  cron jobs
- **50 GB SSD** — substrate + ChromaDB indexes + logs + sealed/
  encrypted storage; budget allocation matters
- **No swap** — by design; swap-thrashing on KVM1 is worse
  than failing fast; OOM-kills are visible signals
- **Hostinger as provider** — chosen for cost + EU-compatibility
  (GDPR-relevant per D-020) + acceptable reliability tier

Constraints derived (Phase-5 architectural):
- **Model size cap**: must fit in 4 GB RAM minus overhead; per
  Phase-6C decision pending (Ollama-class quantised; D-036
  noted Mistral-7B-quantised viable)
- **Concurrent inference cap**: single-active-inference at a
  time; cron jobs sequence rather than parallelise
- **ChromaDB embedded** (not external) per memory budget
- **Per D-058 cron**: most jobs `no_agent: true` (no inference
  cost); inference-jobs queue
- **Per D-054 cardinal self-regulating runtime**: the runtime
  is aware of its envelope; refuses operations that would
  OOM
- **GPU upgrade Phase-6+**: NOT in Phase-5 baseline; if added
  later, hardware-lock is RE-ratified

What this is NOT:
- NOT permanent — Phase-6+ may upgrade; locked for Phase-5
  deployment
- NOT a constraint to apologise for — the limits ARE part of
  the design; bounded-system is feature
- NOT applied uniformly — the host's desktop is separate (where
  this build happens); KVM1 is deployment-target

## Cross-refs

- [[_MOC_technical]]
- [[domains/business/she-costs-money-to-run]] — D-057 axis 3
  cost-base
- [[option-b-layered-native]] — D-059 architecture fits this
- [[two-container-docker-firewall]] — D-058 runs in this
  envelope
- [[memory-provider-abc-d072]] — D-072 designed for envelope
- MIGRATION-LOG D-036 (the host correction lock)

## Source

- Source file: `domains/technical/master-technical.md` §Hardware
  — LOCKED [the host, 2026-05-18]
- Ratification: D-036 host-canon (2026-05-18)
