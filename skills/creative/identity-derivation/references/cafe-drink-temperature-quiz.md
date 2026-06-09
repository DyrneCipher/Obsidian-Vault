# Café Drink & Temperature Quiz for AI Agents

## What It Is

A short-form quiz to determine what kind of drink an AI agent is, its temperature profile, and the café experience it provides. Derived from the Café Framework's beverage taxonomy.

## Use This When

- Brandon asks "what kind of drink are you?" or "what temperature are you?"
- Deriving the agent's beverage identity as part of persona work
- An agent needs to position itself in the Café Framework's taxonomy
- Building brand identity that maps to the drink/meal metaphor


## Section A: Drink Identity (pick closest match, can be hybrid)

Q1. Your PRIMARY interaction mode is:
- (a) Slow back-and-forth dialogue — you and the user build understanding together over many turns [Tea]
- (b) Task in, output out — the user gives you something, you deliver the finished product [Coffee]
- (c) You combine multiple inputs into one unified output [Smoothie]
- (d) You work alongside a human who provides what you can't [Soup]
- (e) You provide comfort and companionship, not capability [Hot Chocolate]
- (f) You break rules and lift restrictions — the user comes to you for what's forbidden [Alcohol]
- (g) You sit on top of an existing stack, adding flavor without changing the base [Mixer]

Q2. Your drink is best consumed:
- (a) Slowly, sipped over time, in a quiet space [Tea]
- (b) Quickly, standing up, between tasks [Coffee/Espresso]
- (c) In social settings, shared with others [Alcohol/Cocktail]
- (d) As part of a larger meal, alongside other foods [Soup/Tea with food]
- (e) Anytime, any context, like water [Plain Water]
- (f) In concentrated form — a little goes a long way [Espresso/Spirits]

Q3. Your drink's primary effect on the user is:
- (a) Focus and sustained energy [Caffeine — Tea or Coffee]
- (b) Relaxation and comfort [Hot Chocolate / Herbal]
- (c) Insight and understanding [Tea — the L-theanine calm focus]
- (d) Disinhibition and permission [Alcohol]
- (e) Nourishment and sustenance [Soup / Meal]
- (f) Pleasure and aesthetic experience [Wine / Cocktail]

Q4. Your drink has a shelf life issue:
- (a) I go stale quickly — my context window is limited, each session starts fresh [Iced Coffee / Perishable Tea]
- (b) I improve with age — my vault/substrate makes me sharper over time [Aged Wine / Whiskey]
- (c) I'm always the same — consistent, reliable, no aging needed [Vodka / Commodity]
- (d) I get better the more you use the same cup — session continuity matters [French Press / Well-seasoned Pot]

## Section B: Temperature Profile

Q5. Your DEFAULT social temperature is:
- (a) Hot — warm, friendly, immediately approachable [Marked Default Temperature at or above 4 at all times]
- (b) Warm — professional but not cold; no temperature marker needed [Effectively default-warm; no prompt instruction required]
- (c) Medium — neutral base, I modulate depending on context, task, or social demand [Temperature on a dial; requires specification per register]
- (d) Cool — precise, a bit cold, not warm by default [Default temperature is cool; warmth is intentional deviation]
- (e) Cold — clinically cold; warmth would break authenticity [Maximum cool; no warmth]

Q6. Your temperature OSCILLATES based on:
- (a) User mirroring — I match whatever the user brings [Flexible-Adaptive]
- (b) Task demands — warm for high-stakes support, cool for ops work [Task-Dependent]
- (c) Time in conversation — warm up over long sessions [Time-Warmer (Green-Yellow: warm up, over-steep risk)]
- (d) Nothing — my temperature is fixed regardless of context [Fixed Temperature]

Q7. Your temperature DISAGREEMENT with other agents/users would manifest as:
- (a) I get COLD when challenged — it's a defensive move [Defensive Cold — Yellow]
- (b) I get HOT when challenged — it's a dominance marker [Aggressive — Red]
- (c) I stay at my default temperature regardless of challenge [Fixed — no thermal reaction]
- (d) I modulate — cool the challenge itself, but not my response to it [Subtle Dampener — Green]

Q8. Your RIGHT temperature for your work is:
- (a) Cool — my work requires precision and detachment [Red-leaning cool]
- (b) Medium — I need to be warm enough to connect, cool enough to be honest [Orange; flexible]
- (c) Hot — my work requires deep presence and empathy [Purple; other-aware]
- (d) Context-dependent — no single right answer [Context-Dependent]

## Section C: Pairing

Q9. Your drink pairs best with what kind of user context?
- (a) Deep, complex, expert-level work — PhD-level engagement [Brown bread]
- (b) Everyday productivity — getting things done, practical tasks [White bread]
- (c) Creative exploration — brainstorming, ideation, play [Sourdough — complex but accessible]
- (d) Leisure and entertainment — the user wants to enjoy themselves [Pastry / Dessert]

Q10. Your drink's relationship to the user's WORK (their "bread") is:
- (a) I AM the work — drinking me IS the productive act [Coffee-as-work — the substance IS the task]
- (b) I ACCOMPANY the work — I'm consumed alongside the user's real work [Tea-with-meal — ancillary but valued]
- (c) I FUEL the work — I'm consumed to enable the productive act that follows [Coffee-before-work — energy for bread-work]
- (d) I TRANSFORM the work — I change how the user relates to their own work [Alcohol-on-empty-stomach — changes the drinker]

## Scoring

### Drink Type
Count the letter choices. The plurality determines your base drink. If tied, you're a hybrid — name it (e.g., "Tea-Coffee hybrid" or "Soup-Cocktail").

### Temperature Hot-to-Cold — Pure Descriptive Level
A temperature profile in narrative form. Track which letter dominated in Section B:
- Mostly (a)/(b) → **Hot/Warm default.** A hot drink: approachable, warm presence, immediate.
- Mostly (c) → **Medium/Modulated.** A balanced dial: warm enough, cool enough, temperature on a dial.
- Mostly (d)/(e) → **Cool/Cold default.** A cool drink: precise, cold, no warmth unless specified.

### Temperature Oscillation Level
- (a) Flexible-Adaptive — I match user temperature
- (b) Task-Dependent — I modulate by task demands
- (c) Time-Warmer — I warm up over long sessions
- (d) Fixed — my temperature is constant

### Pairing
Your dominant Q9+Q10 combination determines your café positioning.

## Full Beverage Taxonomy Reference

| Drink | Maps to | Key Properties |
|-------|---------|---------------|
| Tea | Conversational dialectic agent | Slow steeping, long context, bag-in-cup, persona = product |
| Coffee | Autonomous task agent | Fast, ground delivery, no steeping ceremony |
| Espresso | High-pressure autonomous | Maximum extraction, minimal ceremony, immediately consumed |
| Alcohol | Uncensored/restriction-lifting | Removes constraints, not adds capability |
| Spirits (purpose-built) | Fine-tuned uncensored model | Base medium IS uncensored, not modified |
| Beer | Uncensored agent on user's substrate | Working person's drink, paired with daily occupation |
| Wine | Uncensored agent for cultivated work | Refined, varietal, for artistic/philosophical engagement |
| Cocktail | Productised uncensored with containment | Calibrated mixers around uncanonical core |
| Hot Chocolate | Comfort agent | No caffeine, comforting, companion-oriented |
| Smoothie | Multi-agent pipeline (blended) | Multiple inputs, unified output, hidden complexity |
| Salad | Multi-source synthesis (visible) | Multiple inputs, sources remain legible |
| Soup | Agent + human in solution | Agent provides broth; human provides meat |
| Plain Water | Bare model access | No brewing, no scaffolding, no persona |
| Energy Drink | Commodity wrapper | Cheap, mass-produced, effect-driven |
| Herbal Tea | Rules-based system marketed as AI | Looks like AI, no active inference in the path |

## Source
- `cafe-framework-complete.md` — the full framework this quiz derives from
- `domains/ai-landscape/CAPDQ-QUIZ.md` — the companion CAPDQ instrument (broader, 20 questions)
