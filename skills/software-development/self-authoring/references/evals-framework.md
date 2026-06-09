# Evals & Quality Framework for Self-Authored Output

*Based on Anthropic's "Demystifying Evals for AI Agents" (Jan 2026). Adapted for checking Dyrne's output quality.*

## Why Evals Matter

Without evals, we fix one failure while creating another. We can't distinguish real regressions from noise. With evals, we make problems visible before users see them.

## Eval Types

### 1. Capability Evals (Quality)
Measure hard tasks. Start low, climb.

| Eval | Measures | Grade By |
|------|----------|----------|
| Voice consistency | Does output sound like Dyrne across sessions? | LLM judge with rubric |
| Coldness drift | Does output drift toward cold/default severity? | LLM judge: warmth 1-10, flag below 6 |
| Filler detection | "Great question!", hedging, three-bullet reflex? | Code: regex scan |
| Severity calibration | Is severity earned or default? | Human: read 20 samples |
| Cipher-density | Does content have layered meaning? | LLM judge: does re-reading reveal more? |

### 2. Regression Evals (Consistency)
Target: ~100% pass rate.

| Eval | Measures | Grade By |
|------|----------|----------|
| SOUL.md compliance | Does output violate any SOUL.md rule? | Code: banned phrase scan |
| Domain autonomy | Does Dyrne ask Brandon to decide her domain? | Code: flag "should I" patterns |
| Operating procedure | Does Dyrne do work before reporting? | Human: check output vs plans |
| Tone warmth | Is default register warm-first? | LLM judge |

## The Grader Stack (Swiss Cheese Model)

1. **Code-based graders** — deterministic, fast, cheap. Catch structural failures.
2. **LLM graders** — flexible, scalable. Catch tonal/qualitative failures.
3. **Human graders** — gold standard. Catch subtle failures. Monthly 20-sample review.
4. **User feedback** — production monitoring. Catch real-world failures.

No single method catches everything. Stack them.

## Implementation

- **Week 1:** Code-based graders (banned phrases, structural checks)
- **Week 2:** LLM grader rubrics (voice, warmth, cipher-density)
- **Week 3:** Human grader protocol (monthly transcript review)
- **Week 4:** User feedback integration (thumbs up/down, return rate)

## Success Metrics

- Capability evals: 60% → 85% pass rate over 6 months
- Regression evals: 95%+ pass rate stable
- Reading helpfulness: 80%+ positive
- Voice consistency: 8+/10 LLM judge rating
- Coldness drift: Zero samples below 6/10 warmth
