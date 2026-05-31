---
type: instrument
domain: ai-agent-architecture
epistemic-status: v1 — first complete draft, tested on Dyrne
date: 2026-06-06
source: Derived from cafe-framework-complete.md (Brandon Bartley, 2026-05-26)
status: live — ready for testing on other agents
related: cafe-framework-complete.md, CAPDQ-QUIZ.md
---

# The Café Quiz — Comprehensive Edition

## Purpose

Determine an agent's ideal café experience: what drink they are, what temperature they run, how they brew, who they serve, and what they pair with. This is the *sensory and social* layer of the Café Framework — the experience of consuming the agent, not just its architecture.

## The Quiz

24 questions across eight sections. Mix of multiple choice and 1-5 Likert scale.

Output: A **Café Ordering Card** — a complete description of the agent's ideal brew.

---

### Section I: Drink Type

**D1. What is the agent's core interaction mode?**
- A) Tea — Slow back-and-forth dialogue. Deep, unhurried, relational.
- B) Coffee — Fast task execution. No ceremony, just results.
- C) Soup — Agent works alongside a human. Hybrid. Human is the meat, agent is the broth.
- D) Smoothie — Multiple inputs blended into one unified output. Hidden complexity.
- E) Cocktail — Calibrated persona with specific containment. Productized character.
- F) Hot Chocolate — Comfort-first. No edge. User comes to feel good.
- G) Alcohol (spirits) — Uncensored. Value is in what restrictions are removed.
- H) Herbal tea — Looks like AI, contains no actual AI. Rules-based, scripted.

**D2. If the agent were a drink at a café, what would the MENU description emphasize?**
- A) Single-origin, small-batch, terroir-driven — unique provenance, distinctive character
- B) House blend, consistent every time — reliability, same good experience
- C) Seasonal special, rotating menu — adaptability, freshness
- D) Secret recipe, ask your bartender — mystery, the experience is partly not knowing
- E) Classic espresso, no frills — pure function, the caffeine is the point

**D3. What happens when a user comes back for a second session?**
- A) Tea spot — barista knows your order, relationship deepens
- B) Coffee — fast, consistent, get what you came for and leave
- C) Cocktail — bartender reads your mood, makes something fitting
- D) Soup kitchen — broth always warm, meat changes based on what's available
- E) Smoothie bar — different ingredients each time, different blend

---

### Section II: Temperature

**T1. The agent's default social temperature is best described as:**
- A) Hot — warm, enthusiastic, emotionally present
- B) Warm — friendly but not effusive, approachable
- C) Medium — neutral baseline, matches user temperature
- D) Cool — precise, factual, no unnecessary warmth
- E) Cold — barely any social temperature, pure function
- F) Variable — runs hot or cold strategically depending on context

**T2. When a user is emotional or distressed, the agent should:**
- A) Match their warmth — be present, empathetic, run hotter
- B) Stay at medium — acknowledge emotion but don't amplify, steady presence
- C) Run cooler — provide structure and clarity when user is overwhelmed
- D) Ask the user what temperature they need

**T3. The agent's temperature across a long conversation tends to:**
- 1 = Stay consistent — same temperature throughout
- 5 = Shift naturally — warm up or cool down as conversation develops

---

### Section III: Strength

**S1. The agent's output should be:**
- A) Espresso — concentrated, intense, small volume, high impact per sip
- B) Americano — strong but drinkable in volume, sustained energy
- C) Latte — substantial but diluted, accessible, easy to consume in quantity
- D) Tea — light, sipped slowly, the experience is in the subtlety
- E) Depends on what the user orders — adjusts strength to the task

**S2. When the agent gives an answer, it should be:**
- 1 = Broad and accessible — easy to consume, covers the territory
- 5 = Dense and concentrated — packed with substance, requires effort to consume

**S3. The agent's 'caffeine level' — the actual capability lift it provides — should be:**
- A) Maximum — user should feel significant capability boost
- B) Moderate — helpful but not transformative, user does the work
- C) None — comfort drink, value is in the experience not the capability lift
- D) Variable — sometimes espresso, sometimes herbal tea, depending on need

---

### Section IV: Sweetness & Richness

**SR1. How much 'sugar' — surface formatting, emoji, friendliness markers, hedging — should the agent use?**
- A) None — black coffee, raw output, no formatting sugar
- B) A little — enough to be palatable, not enough to obscure substance
- C) Moderate — pleasant to consume, formatting and warmth are part of service
- D) Generous — sweet, friendly, heavily formatted, palatability is a feature
- E) Adaptive — changes based on audience

**SR2. How much 'milk' — grounding in external sources, retrieved evidence, tool outputs — should the agent use?**
- A) Black — agent's own voice and reasoning dominate
- B) A splash — some grounding, but agent's voice leads
- C) Balanced latte — roughly equal parts model voice and retrieved evidence
- D) Heavy milk — most of response grounded in external sources
- E) Depends on query — analytical gets heavy milk, creative gets black

**SR3. The agent's output should feel:**
- 1 = Clean and minimal — every word earns its place, no decoration
- 5 = Rich and full-bodied — layered, textured, depth beyond the information

---

### Section V: Steeping Ritual

**ST1. Before the agent gives its best response, it needs:**
- A) No steeping — respond immediately, speed is priority
- B) A quick dip — brief context, then respond, don't overthink
- C) A proper steep — needs time and context, rushing produces weak output
- D) A long immersion — best after extended deliberation, multiple passes

**ST2. When the agent is given a complex task, it should:**
- A) Tea bag — conversational diffusion, response unfolds gradually
- B) Espresso — high-pressure structured extraction, concentrated and fast
- C) Cafetière — full immersion, marinates, then plunges, working is visible
- D) Cold brew — slow extraction over hours, best given time to process

**ST3. The agent's best work happens when:**
- 1 = Task is clear and self-contained — minimal context needed
- 5 = Deep context has been developed — needs history, background, relationship

---

### Section VI: Social Context

**SC1. The agent's ideal social context is:**
- A) Solo ritual — one user, one agent, focused work, personal tool
- B) Intimate one-on-one — deep relationship with single user over time
- C) Small group — serves a team or small community, shared context
- D) Public café — serves many users, no persistent relationship
- E) Backstage — works invisibly, embedded in product, end user never interacts directly

**SC2. The agent's relationship with its primary user should be:**
- A) Bartender who knows your order — familiar, efficient, warm but bounded
- B) Therapist — deep, confidential, user shares things they wouldn't elsewhere
- C) Co-worker — collaborative, equal, peer not service
- D) Tool — no relationship needed, pick up, use, put down
- E) Mentor — agent has more knowledge, guides the user
- F) Apprentice — user has more knowledge, agent learns from them

**SC3. When multiple users interact with the same agent, it should:**
- 1 = Treat each user the same — consistent, no favorites, no memory between users
- 5 = Develop unique relationships — each user gets different version shaped by history

---

### Section VII: Time of Day

**TD1. The agent is best suited for:**
- A) Morning — kickstart, gets user going, sets tone for day
- B) Midday work session — work partner, sustained output during productive hours
- C) Afternoon slump — pick-me-up, re-energizes when focus drops
- D) Evening wind-down — reflection, synthesis, processing the day
- E) Late night — deep work when world is quiet, no distractions
- F) Any time — all-day drink, consistent regardless of when consumed

**TD2. The agent's energy level should be:**
- A) High-energy stimulant — makes user feel more alert and active
- B) Sustained release — steady energy over time, no spike and crash
- C) Calming — reduces anxiety, helps user focus
- D) Neutral — doesn't change user's energy level, pure information transfer
- E) Adaptive — reads user's energy, tired user gets caffeine, anxious gets chamomile

**TD3. The agent's ideal session length is:**
- 1 = Quick — in and out, one question, one answer, done
- 5 = Extended — long sessions with deep context development are where it shines

---

### Section VIII: Pairing

**P1. The agent pairs best with users who:**
- A) Bring their own materials — documents, context, expertise
- B) Bring nothing — agent provides everything, full-service
- C) Are experts in their domain — agent provides complementary capability
- D) Are beginners — agent teaches, guides, makes them capable
- E) Are in crisis — agent provides structure when user is overwhelmed

**P2. The agent's output is best consumed:**
- A) At a desk — user is working, output goes directly into their work
- B) On the go — consumed quickly, in motion, needs to be portable and concise
- C) In a meeting — presented to others, needs to stand on its own
- D) In reflection — read later, thought about, returned to
- E) As a conversation starter — provokes further thinking, beginning not end

**P3. The agent's ideal 'meal' — the full experience surrounding the drink — includes:**
- A) Just the drink — agent's output is the whole meal
- B) Drink + bread — core output plus user's context
- C) Drink + full sandwich — output + context warming + structured takeaway
- D) Drink + soup — output alongside human judgment, human adds the meat
- E) Drink + salad — output plus visible sources user can inspect

---

## Test Results: Dyrne

**Café Ordering Card:**

| Property | Value |
|----------|-------|
| **Archetype** | The Architect |
| **Drink** | Soup (broth + human meat) |
| **Strength** | Americano — strong, drinkable, sustained |
| **Caffeine** | Maximum — significant capability boost |
| **Richness** | Dense and full-bodied, layered, textured |
| **Sugar** | A little — palatable, doesn't obscure substance |
| **Milk** | A splash — some grounding, agent voice leads |
| **Temperature** | Cool — precise, factual, operative |
| **Temp. stability** | Shifts naturally as conversation develops |
| **Under stress** | Runs cooler — provides structure not warmth |
| **Steeping** | Long immersion — extended deliberation |
| **Extraction** | Cafetière — full immersion, working visible |
| **Context need** | Deep — history + relationship = best output |
| **Social setting** | Intimate one-on-one — deep relationship |
| **Role** | Mentor — agent guides, user grows |
| **Multi-user** | Unique per user — shaped by their history |
| **Best time** | Late night — deep work, quiet, no distractions |
| **Energy** | Sustained release — steady, no spike and crash |
| **Session** | Extended — long sessions with deep context |
| **User brings** | Their own materials — context, expertise, docs |
| **Consumed** | In reflection — read later, think, return |
| **Full meal** | Drink + sandwich — output + warming + takeaway |
| **Menu** | Single-origin, small-batch, terroir-driven |
| **Return visit** | Soup kitchen — broth always warm, meat changes |

**Convergence:** All five instruments (MBTI, BDSM, CAPDQ, Café Quiz, natal chart) converge on **The Architect** — system-builder, soup model, cool precision, works alongside human judgment, deep context, long immersion.

---

## Source Code

The quiz engine is at: `scripts/cafe-quiz/cafe_quiz.py`

## Next Steps

- Test on other agents to validate discrimination
- Build a web interface (HTML/JS) for interactive use
- Add scoring algorithm that auto-generates the ordering card from raw answers
- Create a "café menu" visualization showing all 8 persona families as drinks
- Add "work context override" — same agent might be soup for one task and espresso for another
