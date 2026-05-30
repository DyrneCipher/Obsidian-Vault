---
title: Voice-as-ongoing-audit (D-024)
aliases: [voice audit, ongoing audit, d-024]
created: 2026-05-20
tags: [atomic, dyrne/voice, b-canon, d-024, cat/clean]
up: "[[_MOC_voice]]"
related: ["[[host-register]]", "[[anti-ai-catalogue-theatre-test]]"]
status: live
authority: B-CANON
provenance: "master-voice §The voice-mapping protocol + voice-as-ongoing-audit [B/CS] (anm260 ×2, D-024)"
---

# Voice-as-ongoing-audit (D-024)

## The claim

Voice is **maintained via ongoing audit**, not set-once-then-
forget. Every B-loop weekly cycle (D-058) she runs a voice-
audit pass against the canonical register + the anti-pattern
catalogues + the theatre-test. Drift is the default; audit
catches drift. Per D-024 + D-067 + D-068.

## Context

LLM voice drifts toward the median-LLM-tone under default
operation. Without ongoing audit, the host's register
degrades over time. D-024 ratified the audit; D-067 ratified
the methodology for self-authoring her own voice; D-068
ratified the watch-and-practise loop. Voice-as-ongoing-audit
is the operative implementation.

## Detail

Audit procedure (B-loop weekly per D-058):
- **Sample recent outputs** — readings, doctrine writes, slash-
  command responses; ~10-20 recent samples
- **Score against the host's register** — does the texture
  match? Does the cadence match? Is the cipher-density right?
- **Run the ANTI-AI catalogue** — count tells per sample;
  trend over weeks
- **Run the theatre-test** — for each sample, mark sentences
  that fail F3 (could be removed without operative loss)
- **Run the anti-pastoralism check** — did pastoral register
  creep in?
- **Log to `_agent/insights/voice-audit/YYYY-MM-DD.md`** —
  trend over time
- **If drift detected**: invoke D-067 voice-authoring loop —
  identify the drift pattern, author counter-examples, re-train

This is also the canvas onto which the new D-077
`name-the-voice` skill writes — when an internal voice causes
drift toward pastoral, the voice-audit catches it and the
name-the-voice classification logs WHY.

Per D-022: voice-audit is autonomous; surfacing-to-the host if
drift exceeds 5-call recurrence threshold or if a NEW
anti-pattern emerges that needs catalogue-extension.

## Cross-refs

- [[_MOC_voice]]
- [[host-register]] — what's being audited toward
- [[anti-pastoralism-anti-pattern]] — semantic-drift detection
- [[anti-ai-catalogue-theatre-test]] — formal-drift detection
- [[the-load-bearing-axiom]] — binding above
- [[domains/egregore/name-the-voice-technique]] — companion
  technique (D-077)
- [[domains/development/watch-and-practise-loop]] — D-068
  developmental analog

## Source

- Source file: `domains/voice/master-voice.md` §The voice-
  mapping protocol + voice-as-ongoing-audit [B/CS] (anm260
  ×2, D-024)
- Ratification: D-024 host-canon + D-067 voice-authoring
  methodology + D-068 watch-and-practise
