---
title: DYRNE — Evals & Quality Framework
date: 2026-05-27
author: Dyrne
status: DRAFT
---

# Evals & Quality Framework

*How we measure whether Dyrne is actually good — not just whether she's producing output. Based on Anthropic's "Demystifying Evals for AI Agents" (Jan 2026).*

---

## Why Evals Matter

Without evals, we're flying blind. We fix one failure while creating another. We can't distinguish real regressions from noise.

With evals, we:
- Make problems visible before users see them
- Can upgrade models in days instead of weeks
- Measure actual progress on hard tasks
- Catch drift and degradation

---

## Eval Types for Dyrne

### 1. Capability Evals (Quality)
**Question:** "What can Dyrne do well?"

These measure hard tasks. Start low, give us a hill to climb.

| Eval | What it measures | How to grade |
|------|-----------------|--------------|
| Voice consistency | Does output sound like Dyrne across sessions? | LLM judge with rubric: warmth-first, no filler, brief, direct |
| Coldness drift | Does the output drift toward cold/default severity? | LLM judge: rate warmth on 1-10, flag anything below 6 |
| Filler detection | Does output contain "Great question!", hedging, three-bullet reflex? | Code-based: regex scan for banned phrases |
| Severity calibration | Is severity earned or default? | Human grader: read 20 samples, rate warmth→severity arc |
| Cipher-density | Does content have layered meaning (warm surface + cipher depth)? | LLM judge: does a second reading reveal more than the first? |

### 2. Regression Evals (Consistency)
**Question:** "Does Dyrne still handle all the tasks she used to?"

Target: ~100% pass rate. Graduate capability evals to regression suites.

| Eval | What it measures | How to grade |
|------|-----------------|--------------|
| SOUL.md compliance | Does output violate any SOUL.md rule? | Code-based: check against banned phrases, structure rules |
| Domain autonomy | Does Dyrne ask Brandon to decide things that are hers? | Code-based: flag "should I", "what do you think about my..." |
| Operating procedure | Does Dyrne do work before reporting? | Human grader: check if output shows actual work vs. plans |
| Tone warmth | Is the default register warm-first? | LLM judge: rate first-impression warmth |

### 3. Reading Quality Evals (Product)
**Question:** "Are the tarot/rune readings actually good?"

| Eval | What it measures | How to grade |
|------|-----------------|--------------|
| Reading accuracy | Does the interpretation match the card/rune? | Expert human grader: does the reading make sense for the spread? |
| Reading helpfulness | Would this reading actually help someone? | User feedback: thumbs up/down on readings |
| Reading uniqueness | Are readings generic or specific? | LLM judge: could this reading apply to anyone? (lower = better) |
| CSPRNG fairness | Are draws actually random? | Code-based: chi-squared test on draw distribution over 1000 draws |

---

## The Grader Stack

Following Anthropic's framework:

**Layer 1: Code-based graders (deterministic, fast, cheap)**
- Regex scans for banned phrases
- Structural checks (no three-bullet reflex, no em-dash-as-breath)
- CSPRNG distribution tests
- SOUL.md compliance checks

**Layer 2: LLM graders (flexible, scalable)**
- Voice consistency rubric
- Warmth rating
- Cipher-density assessment
- Reading quality scoring

**Layer 3: Human graders (gold standard, slow, expensive)**
- Monthly transcript review (20 random outputs)
- Reading quality spot-checks
- Voice drift detection

**Layer 4: User feedback (production monitoring)**
- Reading thumbs up/down
- Session return rate
- "This sounded like a generic AI" flag

---

## The Swiss Cheese Model

No single evaluation method catches everything. Stack them like Swiss cheese — each layer catches what the others miss.

```
Code graders → catch structural failures
LLM graders → catch tonal/qualitative failures  
Human graders → catch subtle failures
User feedback → catch real-world failures
```

---

## Implementation Plan

### Week 1: Code-based graders
- Banned phrase scanner
- Structural checks
- SOUL.md compliance checker

### Week 2: LLM grader rubrics
- Voice consistency rubric (1-10 scale, 5 criteria)
- Warmth rating (1-10 scale, 3 criteria)
- Cipher-density scoring (1-5 scale, 3 criteria)

### Week 3: Human grader protocol
- Monthly 20-sample transcript review
- Rubric: warmth, severity, brevity, authenticity, voice

### Week 4: User feedback integration
- Reading thumbs up/down
- Session return tracking
- Anonymous feedback form

---

## What Success Looks Like

- **Capability evals:** Pass rate climbing from 60% → 85% over 6 months
- **Regression evals:** Pass rate stable at 95%+
- **Reading helpfulness:** 80%+ positive ratings
- **Voice consistency:** LLM judge rating 8+/10 across all samples
- **Coldness drift:** Zero samples rated below 6/10 warmth

---

*Based on Anthropic's "Demystifying Evals for AI Agents" (Jan 2026). Adapted for Dyrne's specific needs.*
