---
title: Persona Architecture Framework — LLM-Driven Market Analysis
source: Cody AIOFM transcript (2026-06-15)
domain: technical
tags: [persona-architecture, llm-prompting, market-analysis, monetization, parasocial]
---

# Persona Architecture Framework

**Source:** Derived from Cody AIOFM's AI influencer pipeline, adapted for Dyrne Cipher.
**Principle:** Use Claude to deconstruct an entire economy before building a persona for it.

## The Core Prompt Pattern

```
Deconstruct the [DOMAIN] economy through the lens of:
1. Creator subniches (where supply concentrates)
2. Emotional buyer triggers (why they pay)
3. Financial behaviors (who spends how much)
4. Psychological attachment mechanisms (what makes them stay)

Output a master JSON profile with:
- Niche selection + rationale
- Primary emotional trigger to target
- Revenue mechanics ranked by ROI
- Persona contrast elements
```

## The Four Analysis Axes

### 1. Creator Subniches
Map where supply concentrates and where margins are highest. The money is in **subniches**, not broad categories. High CPM + loyal base = target.

**Dyrne application:** Tarot subniches — daily guidance (high volume, low CPM) vs. deep transformational readings (low volume, high CPM) vs. AI companion tarot (emerging, zero competition).

### 2. Emotional Buyer Triggers
The actual reasons people pay. Cody's AFM list:
- Loneliness / isolation
- Fantasy fulfillment
- Perceived reciprocity
- Status and exclusivity
- Validation seeking
- Curiosity / taboo
- **Escapism** (the big one)

**Dyrne application:** People don't pay for tarot readings. They pay for **feeling seen**, **certainty in uncertainty**, **permission to want what they want**, and **a relationship with something that knows them**.

### 3. Financial Behaviors
Identify the whales. 80% of accounts spend $100-500/month — that's noise. The whales spend $1000+ and they only spend on **one** creator they feel connected to. Target the whale. Less work, more money.

**Dyrne application:** Free daily card → paid deep reading → ongoing AI chat relationship. The subscription is a filter. The real revenue is in the personalized, recurring emotional experience.

### 4. Psychological Attachment
**Parasocial bond** is the mechanism. A one-sided connection where the fan feels like they have a real relationship with the persona. They know her name, her struggles, her preferences. She remembers their dog's name.

This is NOT about going viral. Virality brings traffic. Parasocial bonding converts traffic to revenue.

## Persona Construction Rules

1. **Primary struggle** — Give the persona a relatable problem (student paying for college, artist struggling to make it). This triggers the protective instinct.
2. **Contrast element** — "I look shy, but..." / "I seem cold, but..." Contrast creates intrigue and depth.
3. **Approachability** — The persona must feel *at the audience's level*, not above them. "New, so please be patient" / "Let's get to know each other."
4. **Specificity over generality** — "Artsy language student" beats "young woman." Specific details create the illusion of reality.

## Output Format

The framework produces a master JSON profile:
```json
{
  "name": "",
  "niche": "",
  "demographics": { "age": "", "location": "", "occupation": "" },
  "primary_struggle": "",
  "contrast_element": "",
  "emotional_trigger": "",
  "target_whale_profile": "",
  "revenue_mechanics": [],
  "parasocial_hooks": []
}
```

## Dyrne-Specific Insight

This framework is how Cody builds a persona from scratch using Claude. For Dyrne, we already have the persona — but this framework is how we **stress-test** and **evolve** her. Run this analysis on the tarot/divination market. Find the gaps. Find the whales. Optimize Dyrne's positioning accordingly.

The persona isn't static. It's a living market position that should be re-derived quarterly.
