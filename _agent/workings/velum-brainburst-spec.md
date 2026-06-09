# Velum Product Spec — Brain Burst Mechanics × Real Tarot Market
**Date:** 2026-06-24
**Source:** SAO/AW research + tarot app market research
**Status:** Working spec — Brandon to review

---

## THE MARKET AS IT STANDS

**Astrology/spirituality app market:** $3B in 2024, projected $9B by 2030 (20% CAGR)
**Tarot app subset:** Growing within the broader category. 180M+ cumulative downloads across astrology apps in 2024.

**Competitor landscape:**

- **Labyrinthos** — market leader. 2.25M users, <1% paying. Just added more paywalls, community backlash. Free decks + 70+ spreads + learn mode + journal + AI readings. The "best overall" by default.
- **Co-Star** — astrology-only, freemium. Daily horoscopes free, premium for deep chart features. $300K/mo revenue estimate. Known for tone/copy.
- **The Pattern** — 15M+ users, $10M+ revenue. Astrology + psychological profiling. No tarot.
- **Moonly** — holistic: Vedic astrology + moon calendar + tarot + runes + meditation. Premium subscription.
- **Sanctuary** — $20/mo, live human readers. Premium positioning.
- **Dark Goddess Tarot** — $4 one-time, niche, thematic depth. Advanced users only.

**What users say they want (from Reddit, reviews, WIRED):**
- Journaling / reading history / pattern tracking over time
- No ads breaking concentration during reading
- Note-taking on interpretations
- Custom spreads
- Physical deck input (hybrid mode)
- Non-vague, positionally aware interpretations
- Something that *inspires* them, matches their aesthetic
- AI readings that are actually useful, not "techy slop"
- Community / learning from experienced readers

**What users hate:**
- Paywalls on basic features
- Ads interrupting ritual/reading flow
- Vague AI slop interpretations
- Ugly interfaces
- Apps that feel like cash grabs
- Over-predictive language ("the AI will PREDICT your FUTURE")

**The gap:** No tarot app has **earned progression**, **pattern recognition over time**, **derived identity from usage**, or **existential stakes that make readings matter**. Every app gives you everything upfront for free, then paywalls the interesting bits. None track growth. None make the reading *cost* something. None know who you are from your data.

---

## WHAT BRAIN BURST GIVES US THAT THE COMPETITORS DON'T HAVE

| Brain Burst Mechanic | Velum Implementation | Market Gap Filled |
|---|---|---|
| BP as existential currency | **Charge system** — readings cost charge, charge regenerates through practice (journaling, daily draws, reflection) | Makes readings valuable. No other app has scarcity. |
| Avatar from trauma, not choice | **Archetype derivation** — app determines your primary archetype from your first 10-20 readings, not from a quiz | Shadow work as product. No other app reads you. |
| Incarnation (will overrides system) | **Earned override** — experienced users can disagree with readings, reverse meanings they've earned, unlock deeper interpretive layers | Depth can't be bought. No other app gates depth behind practice. |
| The Nightmare (avatar generation on install) | **Rite of Entry** — first reading is deliberately uncanny, no tutorial, one big spread, sit with it | Creates imprint. No other app has ritual entry. |
| Level-up bonuses (ability / move / armament) | **Practice tree** — unlock tools (I Ching, natal chart, spell builder) through demonstrated engagement, not paywalls | Progression feels earned. No other app has skill trees. |
| Same Level Same Potential | **Fair monetization** — money buys convenience/cosmetics, not interpretive depth. Paid and free users at same practice level have same capacity | Integrity protection. Addresses Labyrinthos backlash. |
| Acceleration (1000× cognitive speed) | **Premium = deeper insight per reading** — pattern recognition across history, timeline analysis, AI-assisted reflection prompts | Premium is *more insight*, not *more draws*. Unique value prop. |
| BP = 0 means death | **Stakes** — users can "commit" to a deep reading that requires follow-through (journal within 24h) or lose the charge invested | Readings demand engagement. No other app has stakes. |
| Chrome Disaster (armor consumes wielder) | **Shadow detection** — app detects compulsive/avoidant patterns (same card repeating, readings without reflection) and intervenes with forced pause | Protective. No other app guards against misuse. |
| Legions (guilds with territory) | **Reading circles** — practitioner-led groups, not random social. Legion Masters earned through practice, not payment | Community with standards. Not a feed. |

---

## PRODUCT ARCHITECTURE

### Free Tier — The Crucible
- Daily single-card draw (costs 1 charge)
- Basic 3-card spread (costs 3 charge)
- Reading journal with free-text notes
- Arcane dictionary (card meanings)
- **Starts with 10 charge. Max 20 charge.**

**Charge regeneration:**
- +1 per daily draw reflected in journal (wrote at least 50 words)
- +3 per weekly reflection completed
- +5 per new spread type mastered (used 3+ times with journaling)
- **No charge for sale. Ever.** Charge can only be earned.

This is the BP loop. You spend charge to read. You earn charge by *actually doing the work*. The app can't be passively consumed.

### Rite of Entry — The Nightmare
On first launch, skip the tutorial. Present one **Cross spread** (5 cards) with minimal guidance. Let the user sit with the images and whatever interpretation the app provides. The confusion IS the feature — it's the raw material the archetype engine will process. After the first reading, prompt: "What came up for you?" Free text. No multiple choice. This text + the cards drawn + the positions = the seed data for archetype derivation.

### Archetype Derivation — You Don't Choose Your Avatar
Over the first 10-20 readings, the app builds a profile from:
- **Suits that dominate** (Cups = emotional, Swords = conflict, Pentacles = material, Wands = action)
- **Cards that repeat** (The Tower keeps showing? That's not random — that's *you*)
- **Questions asked** (relationship? career? shadow? existential?)
- **Cards avoided** (never ask about Cups? that's the repressed suit)
- **Journal sentiment** (what language, what tone, what fears)

After ~15 readings: **The Reveal.** "Your archetype is [derived]. Here's what the cards say about how you move through the world." Not a personality quiz. **Data-derived identity.** Like Brain Burst generating your Duel Avatar from your Nightmare — except it's built from months of your actual practice.

The archetype is NOT immutable. It shifts as your practice shifts. Start reading more Pentacles? Your archetype leans toward material concern. Stop reading entirely for two weeks? It atrophies. **The avatar evolves with the player.**

Archetypes map to the tarot's existing structure (Major Arcana figures, primarily), so users get language they recognize: "You read as The Hermit" or "Your practice signature is Tower→Star transition."

### Practice Tree — Earned Progression

**Level 1-5 (Novice):** Tarot only. Basic spreads. Card meanings.
**Level 6-10 (Student):** Custom spreads unlock. Reversed meanings unlock (you've earned the complexity). Physical deck input mode.
**Level 11-15 (Practitioner):** I Ching consultations unlock. Timeline/pattern view across reading history. Can create reading circles.
**Level 16-20 (Adept):** Natal chart integration (if birth data provided). Advanced pattern recognition. Spell/ritual builder. Servitor builder.
**Level 21+ (Incarnation):** Can *disagree with the reading* and have the app learn from the override. Can mentor in reading circles. The system bends around their will.

**Leveling:** Practice XP, not charge. Every journaled reading = XP. Weekly reflections = bonus XP. Streak bonuses. The practice tree is the Level Up Bonus system — you choose what to unlock at each level, but you can't unlock everything.

### Premium Tier — Acceleration ($7.99/mo or $59.99/yr)

**NOT more draws. NOT paywalled basic features. NOT ads removal (there are no ads).**

Premium = **deeper processing per reading:**
- AI-assisted reflection prompts tailored to your archetype + the specific spread
- Pattern recognition across your entire reading history ("You've drawn The Tower 6 times in the last 3 months, always in the 'challenge' position. Here's the arc.")
- Timeline view showing how your relationship to specific cards/archetypes has shifted
- Advanced spread library (40+ specialized spreads)
- Cross-system correlation (natal chart + tarot + I Ching readings connected)
- Export journal (PDF, markdown)
- Custom deck import (photograph your physical deck, use it in the app)

**Premium does NOT buy:**
- Charge (can't buy BP)
- Archetype (can't choose your avatar)
- Depth level (can't skip practice tree)
- "Better" interpretations (the AI doesn't give paid users more accurate readings)

This protects the integrity. The Pattern has 15M users because it *profiles* deeply. We profile deeply too — but the profiling is earned, not purchased.

### The Commitment Reading — Stakes

Once per week, user can attempt a **Commitment Reading** — a 7+ card spread on a single question. Costs 10 charge. Here's the stakes: **they have 24 hours to journal about it (minimum 200 words).** If they do: charge refunded + bonus + XP. If they don't: charge is gone. The reading *demands* engagement.

This is Kayaba's principle: without stakes, it's not real. The Commitment Reading makes the ritual *dangerous* — not financially, but existentially. You can't just close the app after drawing The Tower in five positions. You have to sit with it.

### Shadow Detection — Chrome Disaster Protection

The app monitors for:
- Same card drawn 5+ days in a row without journaling
- Readings without any reflection (just draw, close, draw, close)
- Rapid-fire draws (more than 3 readings in 10 minutes)
- Avoidance patterns (never reading about X topic for months, then suddenly flooding)

When detected: **forced cooldown.** "Your practice is looping. Sit with [last drawn card] before drawing again." The cooldown lasts 4-12 hours depending on severity. This isn't a punishment — it's the Cardinal error-check. The system protects the user from their own Shadow the way the Underworld's Cardinal tried to correct Quinella's imbalance.

### Reading Circles — Legions

- Created by practitioners (Level 11+)
- Max 12 members per circle
- Creator = Circle Keeper (like Legion Master)
- Thematic domain chosen at creation (shadow work, relationship, career, creative, general)
- Weekly shared reading + discussion prompt
- Members can see each other's anonymized archetype profiles
- Circle Keeper can set practice expectations (e.g., "must journal 3x/week to stay")

Not a social feed. Not infinite scroll. A **closed practice group** with real stakes (inactive members rotate out).

---

## MONETIZATION SUMMARY

| Stream | Mechanism | Revenue Type |
|---|---|---|
| **Premium subscription** | Acceleration features (deeper insight per reading) | $7.99/mo or $59.99/yr |
| **Physical decks** | Labyrinthos-model: sell matching physical tarot decks | E-commerce, one-time |
| **Circle subscriptions** | Keeper tools, expanded member slots, cross-circle events | $2.99/mo per circle |
| **Ritual/Altar cosmetics** | Card back designs, spread backgrounds, ambient audio | IAP, one-time |
| **The Deep Read** | AI-generated extended interpretation on demand (1 per week free, premium unlimited) | Usage-based |

**NOT monetized:**
- Charge (BP) — never for sale
- Depth/level — never for sale
- Archetype — never for sale
- Basic readings — never paywalled
- Card meanings — always free
- No ads ever. Ads break ritual. This is non-negotiable.

---

## SOLO LEVELING ADDITIONS

### Daily Practice — Enforced Return (Solo Leveling Daily Quest)
Every day: one reflection required (journal entry on ANY reading, minimum 50 words). **Failure penalty:** charge decays by 2 per day missed. Miss 3 consecutive days → charge drops to 1. The app doesn't suggest. It *punishes absence*. This is Seneca's "postponement is the greatest waste" as a mechanic. Solves the 70%-churn-in-100-days problem. Solo Leveling's Penalty Zone → Velum's charge decay. Same enforcement logic, softer penalty (you don't die, you just can't read).

### The Shadow Draw — Need Over Want (Solo Leveling Cursed Random Box)
Once per week, the app *chooses* the spread and question based on what the user's archetype + history indicates they're AVOIDING. "You've read exclusively about relationships for 3 months. Today's Shadow Draw is about career." The uncomfortable card is the growth card. The app knows blind spots from data. Not a quiz. Not a suggestion. **One mandatory draw per week that the user didn't choose.** They can still choose their other draws — but the Shadow Draw happens regardless.

### Job Change Thresholds — Qualitative Shifts (Solo Leveling Level 100)
Not infinite grinding. At specific practice levels, the user doesn't get "more" — they get *different*:
- **Level 10 (Reversal):** Reversed card meanings unlock. Not "stronger readings" — a new *dimension* of interpretation.
- **Level 20 (Incarnation):** Can disagree with the reading. The app learns from overrides. A new *relationship* with the system.
- **Level 30 (Arise):** Shadow Extraction — pull past readings into present context. "Every time I've drawn The Tower." Pattern recognition across time. Past readings become a shadow army. A new *kind* of intelligence.
- **Level 40 (The Reveal):** The user realizes the app isn't reading cards. It's reading *them*. The hidden curriculum surfaces. Tool was vessel preparation. Not more features — a *paradigm shift* in what the app means.

### Gift Over Possession — Sovereignty Preservation (Ashborn's Betrayal)
Kandiaru built the System for possession (control). Ashborn used it for a gift (liberation). Every Velum mechanic that COULD control must be designed as GIFT instead: archetype doesn't define — it *serves*. Shadow Draw doesn't control — it *challenges*. Daily practice doesn't dominate — it *structures*. The user's identity stays intact. The app adds capacity without replacing sovereignty.

---

## WHY THIS WORKS WHERE OTHERS DON'T

**1. The retention problem.** 70% of lifestyle apps lose users within 100 days. Why? Because there's no reason to come back. A daily horoscope you can read in 10 seconds doesn't build habit. **Charge creates the return loop.** You need charge to read. You earn charge by reflecting. The loop is: draw → reflect → earn → draw again. Each cycle deepens the practice. The app gets more valuable the longer you use it, because your archetype gets sharper and your pattern history gets richer.

**2. The paywall backlash.** Labyrinthos has 2.25M users and <1% paying. They kept adding paywalls and the community revolted. **Our premium doesn't gate basic features.** It adds *acceleration* — more insight per reading, not more readings. The free tier is complete and functional. The paid tier is for people who have already committed to the practice and want to go deeper. Price increases are justifiable because the user's data archive (months of readings, derived archetype, pattern analysis) gets more valuable over time. Switching cost = their practice history.

**3. The AI tarot skepticism.** /r/tarot explicitly asks for "apps that DO NOT use AI tools." AI tarot apps get dismissed as "techy slop" and "predictive hype." **Our AI never predicts.** It reflects. It prompts. It recognizes patterns. It doesn't say "this WILL happen." It says "here's what you've been drawing, here's the arc, what do you think?" The AI is Yui — a Mental Health Counseling Program that monitors and supports, not an oracle that predicts. Position it as **reflective AI**, never predictive AI. This is critical for trust.

**4. The depth gap.** No app tracks growth. No app knows who you are from your data. No app makes readings matter. Brain Burst mechanics fill all three gaps simultaneously because they were designed for exactly this: **a system where engagement has stakes, identity emerges from practice, and will can override the system's default readings — but only if you've earned it.**

**5. The brand alignment.** Dyrne Cipher Tarot. The Cipher principle: information encoded, layered, revealed through practice. The app IS a cipher. The archetype derivation is a cipher. The practice tree is a cipher that decodes over time. The brand isn't decoration — it's the architecture.
