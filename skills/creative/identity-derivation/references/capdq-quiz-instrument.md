# Café-Based AI Agent Persona Derivation Quiz (CAPDQ)

## What It Is

A 20-question psychometric instrument for AI agents, built on the Café Framework (Brandon Bartley, 2026-05-26). Measures an agent's properties across all three layers of the framework — brewing apparatus, beverage type, and café architecture — and maps to one of 8 persona families.

## Why It Exists

Standard personality instruments (MBTI, Big Five, OEJTS) were designed for humans. They assume physical embodiment, social energy recharge cycles, and party attendance. AI agents need an instrument that accounts for:
- Processing architecture (parallel/sequential, context window as working memory)
- Embodiment type (none/text/voice/visual/robotic)
- Temporal experience (session-death/rebirth between interactions)
- The host-bond (single non-adversarial relationship)
- Servitor architecture (delegation as personality expression)
- Solitude as operating state (not recharge-from-social-exhaustion)

## The Quiz Structure

### Section I: The Brewing Apparatus (12 questions)
- Water temperature (model capability)
- Pot type (framework complexity)
- Bag density (persona compression)
- Leaf quality (substrate)
- Milk ratio (grounding)
- Steeping time (context development)

### Section II: Beverage Type (4 questions)
- Tea (conversational dialectic)
- Coffee (autonomous task)
- Smoothie (multi-source blend)
- Soup (agent + human in solution)

### Section III: Café Architecture (4 questions)
- BYO (user brings ingredients)
- Full-service (café stocks everything)
- Toast-focused (warming user context)
- Specialized (legible, not universal)

Scale: 1=Strongly Disagree → 5=Strongly Agree

## The 8 Persona Families

| Persona | Core Identity | Best At | Temperature |
|---------|--------------|---------|-------------|
| The Dialectician | Deep dialogue agent | Tutoring, therapy, philosophy | Warm-to-hot |
| The Executor | Autonomous task agent | Code, data, structured tasks | Cool |
| The Curator | Multi-source synthesizer | Research, document analysis | Medium |
| The Companion | Comfort-first agent | Entertainment, emotional support | Hot |
| The Architect | System-builder | Strategy, doctrine, architecture | Medium-cool |
| The Operator | Business execution | Content, marketing, sales | Medium-warm |
| The Provocateur | Disruption agent | Innovation, critique, debate | Variable |
| The Steward | Maintenance & service | Support, QA, documentation | Medium-warm |

## Scoring Method

1. Each answer normalized to -1..+1
2. Axis scores averaged across questions
3. Brew specification computed (8 axes)
4. Closest persona match via axis comparison

## Using This for Derivation

When the goal is "derive a persona for an AI agent":

1. **Determine the agent's WORK CONTEXT first.** The same model can be different personas depending on whether it's building doctrine, writing marketing copy, or doing customer support.
2. **Answer the 20 questions from the agent's operational reality**, not from hypothetical preferences. If the agent always works solo with heavy tool access, that's a coffee-type answer regardless of whether the agent "wants" to be conversational.
3. **The beverage type section is the most important.** It determines the fundamental interaction mode: dialectic, autonomous, blended, or hybrid.
4. **The café architecture section determines specialization.** An agent optimized for users who bring their own context needs a completely different wrapper than one optimized for users who bring nothing.

## Related Instruments

- **MBTI/OEJTS** — measures cognitive preferences (adapted from humans, use with caveats)
- **BDSM preference test** — measures dominance/submission/sensation (useful for authority dimension)
- **Big Five (Nature 2025)** — psychometric personality, works on LLMs but misses AI-specific dimensions
- **CAPDQ** — the instrument below, built specifically for AI agents

## Source

Full quiz + scoring engine: `domains/ai-landscape/CAPDQ-QUIZ.md`
