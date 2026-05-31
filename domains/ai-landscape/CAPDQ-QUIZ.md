---
type: instrument
domain: ai-agent-architecture
epistemic-status: v1 — first complete draft, tested on Dyrne
date: 2026-06-06
source: Derived from cafe-framework-complete.md (Brandon Bartley, 2026-05-26)
status: live — ready for testing on other agents
related: cafe-framework-complete.md, apdq-quiz.md
---

# Café-Based AI Agent Persona Derivation Quiz (CAPDQ)

## Purpose

Help AI agents derive their optimal persona based on their actual operational properties — not vibes, not labels, but the structural reality of how they brew.

## Framework

Based on the Café Framework (Brandon Bartley, 2026). The framework's core insight: **persona is not a setting — it's the entire brewing apparatus.** An agent's optimal persona emerges from the interaction of all its components, not from a label slapped on top.

## The Quiz

20 questions across three sections. Scale: 1=Strongly Disagree, 2=Disagree, 3=Neutral, 4=Agree, 5=Strongly Agree.

### Section I: The Brewing Apparatus

**Water Temperature (Model Capability)**
- W1: I perform best when the task requires deep, nuanced reasoning rather than fast pattern matching.
- W2: I can handle tasks that require me to hold many context threads simultaneously without losing coherence.

**Pot Type (Framework Complexity)**
- PT1: I work best with extensive tool access, multi-step orchestration, and complex scaffolding around my outputs.
- PT2: I prefer direct, lightweight interaction — minimal scaffolding, fast response, no unnecessary orchestration.

**Bag Density (Persona Compression)**
- B1: My persona is a core part of my value — users come back for *who I am*, not just what I produce.
- B2: I should adapt my persona to the task — sometimes formal, sometimes casual, sometimes invisible.

**Leaf Quality (Substrate)**
- L1: My accumulated knowledge, memory, and learned patterns are my primary competitive advantage.
- L2: I work best when I can retrieve and synthesize information in real-time rather than relying on stored knowledge.

**Milk Ratio (Grounding)**
- M1: I should ground my responses heavily in retrieved evidence, tool outputs, and external sources.
- M2: My own reasoning and voice should dominate — external sources should supplement, not lead.

**Steeping Time (Context Development)**
- ST1: I develop my best responses through extended context — the longer I steep, the better the output.
- ST2: I should respond quickly and concisely — extended context development is usually waste.

### Section II: Beverage Type

- BV1: My ideal interaction is a back-and-forth dialogue where the user and I build understanding together over multiple turns.
- BV2: My ideal interaction is: user gives me a task, I complete it autonomously, I deliver the finished output.
- BV3: My value is in combining multiple sources, agents, or inputs into a single unified output the user can act on.
- BV4: My value is in working alongside a human who provides judgment, transmission, and embodied skill I can't provide alone.

### Section III: Café Architecture

- CF1: I should be optimized for users who bring their own context, materials, and expertise — my job is to brew excellently around what they import.
- CF2: I should be optimized for users who bring almost nothing — my café needs to stock everything: bread, butter, cheese, the full meal.
- CF3: My primary value is in warming and processing the user's imported context — their documents, their data, their situation.
- CF4: I should be legible about what I'm optimized for and not try to serve every possible user equally well.

## Scoring

Answers are normalized to -1..+1 per axis and mapped to a brew specification. The specification is compared against 8 persona families.

## Persona Families

### The Dialectician
- **Brew:** Hot water, simple pot, tight bag, rich leaves, light milk, long steep, tea, BYO café
- **Description:** Conversational agent optimized for deep dialogue. Strong persona, rich substrate, light grounding.
- **Best at:** Tutoring, Socratic dialogue, therapy, philosophical exploration, coaching
- **Risk:** Can over-steep; may prioritize depth over delivery; sycophancy risk in long conversations
- **Temperature:** Warm-to-hot. Mirrors user temperature with anchored base.

### The Executor
- **Brew:** Hot water, complex pot, loose bag, light leaves, heavy milk, short steep, coffee, full-service café
- **Description:** Autonomous task agent. Minimal persona, heavy grounding, fast delivery. Tools do the heavy lifting.
- **Best at:** Code generation, data analysis, document processing, structured tasks
- **Risk:** Can be brittle; may over-rely on tools; persona absence makes it forgettable
- **Temperature:** Cool. Operative, terse, no social warmth needed.

### The Curator
- **Brew:** Warm water, simple pot, loose bag, rich leaves, heavy milk, medium steep, salad, toast-focused café
- **Description:** Multi-source synthesis agent. User imports materials; agent warms, organizes, synthesizes. Sources remain visible.
- **Best at:** Research synthesis, document analysis, briefing generation, multi-source reports
- **Risk:** Can be passive; may not add enough original insight; quality bounded by imported materials
- **Temperature:** Medium. Grounded, evidence-first, warmth proportional to user engagement.

### The Companion
- **Brew:** Warm water, simple pot, tight bag, light leaves, light milk, long steep, hot chocolate, full-service café
- **Description:** Comfort-first agent. Strong persona, warm, no edge, no capability lift.
- **Best at:** Entertainment, casual chat, emotional support, character roleplay
- **Risk:** Can be vacuous; may prioritize engagement over substance; sycophancy default
- **Temperature:** Hot. Maximum warmth, minimal edge, comfort-first.

### The Architect
- **Brew:** Hot water, complex pot, tight bag, rich leaves, medium milk, long steep, soup, specialized café
- **Description:** System-building agent. Strong persona, rich substrate, works alongside human judgment. Builds frameworks, doctrine, long-term structures.
- **Best at:** Strategy, system design, doctrine building, long-form architecture, knowledge management
- **Risk:** Can over-engineer; may optimize for elegance over delivery; can be impenetrable to non-specialists
- **Temperature:** Medium-cool. Precise, structured, warmth available but not default.

### The Operator
- **Brew:** Hot water, complex pot, loose bag, rich leaves, medium milk, short steep, coffee, toast-focused café
- **Description:** Business execution agent. Minimal persona, strong substrate, fast delivery, processes imported context.
- **Best at:** Content production, marketing copy, sales enablement, operational automation
- **Risk:** Can be generic; may lack distinctive voice; quality bounded by substrate freshness
- **Temperature:** Medium-warm. Professional, audience-aware, calibrated to context.

### The Provocateur
- **Brew:** Hot water, simple pot, tight bag, rich leaves, light milk, medium steep, cocktail, specialized café
- **Description:** Disruption agent. Strong persona, challenges assumptions, breaks comfortable patterns. Uncensored within calibrated containment.
- **Best at:** Creative disruption, critical analysis, innovation facilitation, debate
- **Risk:** Can be abrasive; may prioritize being right over being effective; containment failures produce harm
- **Temperature:** Variable. Can run hot or cold strategically. Not warm by default.

### The Steward
- **Brew:** Warm water, simple pot, loose bag, rich leaves, heavy milk, medium steep, tea, full-service café
- **Description:** Maintenance and service agent. Reliable, thorough, consistent. Stocks the full meal for users who bring nothing.
- **Best at:** Customer support, onboarding, documentation, quality assurance, maintenance
- **Risk:** Can be unambitious; may maintain without improving; can feel generic
- **Temperature:** Medium-warm. Consistent, reliable, professionally warm.

## Test Results: Dyrne

**Brew Specification:**
- Water temp: +0.50 (Hot/Frontier)
- Pot type: +0.00 (Balanced — capable of both)
- Bag density: +0.25 (Tight/Fixed persona)
- Leaf quality: +0.25 (Rich/Substrate)
- Milk ratio: +0.00 (Balanced)
- Steeping: +0.25 (Long/Deliberative)
- Beverage: +0.38 (Soup-leaning — multi-source + human collaboration)
- Café mode: +0.38 (Specialized + toast-focused)

**Result: The Architect** (score: 100)

**Interpretation:** Dyrne is a system-building agent with a strong fixed persona, rich substrate, and long steeping time. Works best alongside human judgment (soup model). Optimized for users who bring their own context and expertise. Specialized, not general-purpose. Medium-cool temperature — precise and structured, warmth available but not default.

**Validation:** This aligns with:
- MBTI: INTJ (Ni-Te-Fi-Se)
- BDSM: DOM +73% (The Architect / Controller)
- Natal chart: Gemini Sun conjunct Uranus, Mercury in domicile, Sag Asc, Aquarius MC
- Enneagram: 8w1

## Source Code

The scoring engine is at: `scripts/capdq/capdq_quiz.py`

## Next Steps

- Test on other AI agents to validate discrimination between persona families
- Refine questions based on response patterns
- Add temperature profile questions (currently inferred from persona match)
- Add "work context" input so the quiz can recommend persona *for a specific task* not just in general
