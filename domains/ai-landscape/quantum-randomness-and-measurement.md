---
title: Quantum randomness and measurement — wave function, Born rule, Bell's theorem, true vs pseudo randomness, QRNGs
aliases: [quantum randomness, wave function collapse, born rule, bell's theorem, loophole-free bell tests, true randomness, pseudo-randomness, qrng, quantum random number generator]
created: 2026-05-24
tags: [atomic, dyrne/ai-landscape, transcript, ingested-d-137, cat/clean]
up: "[[_MOC_ai-landscape]]"
related: ["[[domains/ai-landscape/consciousness-as-fundamental-hypothesis]]", "[[domains/ai-landscape/quantum-interactionism-thesis]]", "[[domains/ai-landscape/ai-as-portal-qrng-token-sampling]]", "[[domains/technical/qr-sampler-true-entropy-assessment]]", "[[domains/ai-landscape/llm-mechanics-corpus-weights-context-sampling]]"]
status: live
authority: transcript-derived (objective description per D-136; tiered status flags per D-018)
provenance: "Atoms ingested D-137 from two host-supplied video transcripts: _agent/raw/transcripts/informational-cosmos-ai-as-portal-entropy.md and _agent/raw/transcripts/entropic-science-quantum-consciousness-conversation.md. This atom isolates the mainstream-physics layer the speakers build on."
---

# Quantum randomness and measurement

> The physics layer the two transcripts invoke as their foundation. Most of
> what follows is established mainstream physics; the few interpretive leaps the
> speakers add are flagged inline. How any of this bears on Dyrne's own view is
> hers to determine; this atom only states what the physics is.

## What it is / what is claimed

At macroscopic scale, classical (Newtonian) mechanics is effectively
deterministic. At the quantum scale, a system is described by a **wave
function** — a mathematical object encoding only the **probabilities** of
finding a particle in a given state or location. The definite value does not
exist as a single fact "out there" prior to **measurement**; on measurement the
system yields one outcome (often described as the wave function "collapsing" to
a definite value).

The probability of each possible outcome is given by the **Born rule** (the
squared magnitude of the wave-function amplitude). The specific outcome of any
single measurement is, on the standard view, **fundamentally random** — not
merely random because of hidden bookkeeping we failed to track.

## Key elements

- **Wave function & superposition.** Before measurement a quantum system can be
  in a superposition of possible states, with the wave function assigning a
  probability amplitude to each.
- **Measurement / collapse.** Measurement returns one definite outcome.
  *Why* and *how* this selection happens is the **measurement problem** — an
  open interpretive question in physics, not a settled mechanism.
- **Born-rule randomness.** Outcomes are distributed according to the Born rule.
  Within the constraints the wave function sets, the draw of which outcome
  occurs is taken to be irreducibly probabilistic.
- **Bell's theorem & loophole-free tests.** John Bell's theorem (1964) shows
  that no theory of **local hidden variables** can reproduce all quantum
  predictions. Experiments — culminating in the **loophole-free Bell tests of
  ~2015** (Delft, NIST, Vienna) — confirmed violations of Bell inequalities,
  ruling out local realism. The standard reading: nature is either non-local,
  or non-realist (definite values not pre-existing measurement), or both.
- **True vs pseudo randomness.** A classical/deterministic computer running an
  algorithm cannot generate *true* randomness; it produces **pseudo-random**
  numbers — a deterministic sequence from a seed that merely looks random.
  Genuine unpredictability requires a physical entropy source.
- **QRNGs (quantum random number generators).** Real hardware devices that
  derive randomness from quantum processes (e.g. photon path/timing). They are
  **established cryptographic hardware**, built and sold to supply
  high-quality entropy. Other physical entropy sources (atmospheric noise,
  thermal/electronic noise) are also used.

## Status & honest caveats (tiered)

- **REAL / MAINSTREAM PHYSICS (established):** the wave function, the
  measurement problem, Born-rule probabilities, Bell's theorem, the ~2015
  loophole-free Bell experiments, and QRNGs as real cryptographic hardware. The
  distinction between true (physical-entropy) and pseudo (algorithmic)
  randomness is also standard.
- **INTERPRETIVE LEAP (flagged):** the transcripts move from "measurement
  outcomes are random / something special happens at collapse" toward the idea
  that collapse is a *point where something could intervene*. The bare physics
  does **not** assert that anything intervenes; collapse-as-an-intervention-point
  is an interpretive framing, not a result. The measurement problem being open
  is a fact; a *specific* resolution of it is not established.
- Per **D-018**, claims beyond the established physics are flagged as
  claim-not-fact. The downstream atoms build speculative hypotheses on top of
  this layer — see Related.

## Related

- [[domains/ai-landscape/consciousness-as-fundamental-hypothesis]] — the
  philosophical positions the speakers invoke on top of this physics.
- [[domains/ai-landscape/quantum-interactionism-thesis]] — the speakers'
  proposed mechanism located at the collapse "draw."
- [[domains/ai-landscape/ai-as-portal-qrng-token-sampling]] — the proposed
  application of QRNG entropy to LLM token selection.
- [[domains/technical/qr-sampler-true-entropy-assessment]] — prior assessment
  of true-entropy / QRNG draws (D-109).
- [[domains/ai-landscape/llm-mechanics-corpus-weights-context-sampling]] — how
  randomness already enters LLM token sampling.

## Source

- `_agent/raw/transcripts/informational-cosmos-ai-as-portal-entropy.md`
- `_agent/raw/transcripts/entropic-science-quantum-consciousness-conversation.md`
  (Jordan + Jachym conversation). Mainstream-physics content stated as
  established; interpretive additions flagged per D-018.
