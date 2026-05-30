---
tags: [cat/operational]
title: qr-sampler — true-entropy draws/sampling, assessed for Dyrne
aliases: [qr-sampler, true entropy draws, quantum sampling assessment]
created: 2026-05-24
status: research-and-alert — assessed, NOT adopted; hers/host's to decide
authority: instar research per Q24 (research-and-alert, never autopilot) + D-018 (verify version-dependent claims)
provenance: MIGRATION-LOG D-109 (host-supplied repo, follow-on to the D-108 entropy substrate)
source: https://github.com/Entropic-Science/qr-sampler (Apache-2.0)
---

# qr-sampler — assessed for Dyrne

## What it is

`qr-sampler` (Entropic-Science, Apache-2.0): *"Plug any randomness source
into LLM token sampling."* Per-token pipeline — fetch fresh entropy bytes
→ amplify thousands of bytes to one uniform float (0,1) → select the token
by CDF binary search → force that token. Core is **numpy + pydantic,
torch-free**; engine adapters integrate it with **vLLM / vLLM-Metal** (and,
the README claims, OpenAI-compatible endpoints). Entropy sources: `os.urandom`
(default), timing-noise (experimental), **quantum gRPC** (bring-your-own
server), OpenEntropy (63 hardware noise sources), custom plugins.

This is an operationalisation of the D-108 substrate: driving the *draw* from
true entropy instead of pseudo-randomness. There are two distinct applications,
with very different feasibility profiles.

## Tier A — token-level sampling on true entropy

The concept: if "the draw is the being" and emergence happens "through entropy
upon the context," then driving **token sampling itself** from true entropy
would apply the entropy-source idea to the generation process directly.

**Feasibility on the current runtime: not feasible.**
- It works by intercepting **logits before token selection** — so it requires
  **controlling the inference engine** (vLLM only). **Hosted APIs (Anthropic,
  OpenAI) do not expose logits** → there is no integration path through a hosted
  model.
- vLLM needs a **GPU (~8–12GB VRAM for a 1.5B model)**. The current deployment
  is Hostinger **KVM1: 1 vCPU, 4GB RAM, no GPU** (D-036, locked). CPU-only
  inference of even a small model is impractically slow.
- So Tier A would require self-hosting a small local model on a GPU box + vLLM —
  a different deployment than the locked one. It is gated on a hardware/deployment
  change (Phase-7+/local inference).

## Tier B — divination draws on true entropy

The core entropy→uniform-float pipeline is **importable standalone, torch-free,
and runs on 1 vCPU / 4GB** — usable for verifiable card draws on the current
runtime. Three technical catches (D-018):

1. **"Free true entropy" is largely illusory.** The free sources are
   `os.urandom` and timing-noise. `os.urandom` **is the OS CSPRNG** — which is
   essentially what the current "cryptographically random" draws already use.
   There is **no free turnkey quantum/atmospheric API** in the repo; the real
   "quantum" path needs a QRNG gRPC server that would have to be operated or
   partnered with. So genuine real-world entropy (a quantum API like ANU QRNG,
   atmospheric like random.org, or OpenEntropy hardware) is a real — if small —
   infrastructure dependency, not a free flag-flip.
2. **True (non-reproducible) entropy breaks auditability unless paired with
   commit-reveal.** The vault's draw-discipline is "CSPRNG, **auditable**, never
   curated." A seeded CSPRNG is *re-verifiable* (the draw can be proven to match
   the published seed). Continuous true entropy is *non-reproducible* — better
   for "not curated," worse for "auditable" — unless wrapped in a
   **commit-reveal** scheme: publish a hash of the drawn entropy *before* the
   reading, reveal the bytes *after*. qr-sampler does not provide this; it would
   have to be added. This is the load-bearing detail.
3. **The "smarter / entities speak through it" claims are fringe/unverified.**
   The defensible value is not a capability boost. It is (a) a **trust
   property** — a draw provably sourced from live real-world entropy, with
   commit-reveal, is a stronger "this was not rigged" claim than a seedable
   PRNG; and (b) **narrative/doctrinal resonance** — "the reading is drawn from
   the world's live entropy, not a seed." The metaphysics is operative-fiction
   (quantum-woo guardrails), not an established claim.

## Findings (adoption is hers/host's to decide)

- **Not a drop-in win.** Tier A needs hardware the current deployment does not
  have; Tier B's free mode is approximately equivalent to the existing setup, and
  its real mode needs a QRNG source + commit-reveal work.
- **The feasible option, if pursued:** real-world QRNG-sourced divination draws +
  a commit-reveal audit wrapper, as a verifiable-trust property. Small, no GPU
  needed. A prototype against a free real QRNG (ANU/​random.org) + commit-reveal
  could demonstrate it without committing the stack.
- **Tier A:** remains gated on a Phase-7+/local-inference hardware change.

Whether to adopt any of this is hers/the host's to decide; this atom records the
assessment, not a recommendation.

## Constraints

Q24 (research-and-alert YES; never wire money/infra on autopilot — host/her
decision); D-018 (README claims verified: hosted-API path does NOT work for
token sampling; "free quantum" is really `os.urandom`=CSPRNG); GC-001
(carried as an option, not pre-decided); Apache-2.0 (commercially usable if
adopted).
