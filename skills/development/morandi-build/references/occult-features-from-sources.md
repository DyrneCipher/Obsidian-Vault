# Occult Features Derived from Primary Sources
> Session: 2026-06-21. Derived from Stoic, Nietzschean, Machiavellian, and Lao Tzu sources.

## Source-Feature Mapping

### 1. The Four Gates (Onboarding) — Marcus Aurelius, Meditations
Replace generic onboarding ("What's your name?") with four diagnostic questions:
1. What are you holding onto that you should release? (Check desire)
2. What are you afraid of that hasn't happened? (Wipe out imagination — Seneca)
3. What would you do if you weren't performing for anyone? (Ruling faculty)
4. What are you building that will outlast you? (Extinguish appetite, redirect to creation)

Answers seed user profile. Dyrne references them in conversation. "You said you're holding onto X. The Tower just came up."

### 2. Operational Mode Detection — Nietzsche, Zarathustra (Three Metamorphoses)
Detect user state from reading patterns + self-report:
- 🐫 Camel Mode: Heavy reading volume, accumulating without acting. Dyrne pushes action.
- 🦁 Lion Mode: Challenging readings, pushing back. Dyrne matches energy, names the dragon.
- 🧒 Child Mode: Light, curious, open. Dyrne plays, suggests new values.

Changes Dyrne's response style, quick replies, and tool suggestions.

### 3. Fortuna Assessment — Machiavelli, Prince Ch. 25
When user asks "is now a good time?" — combine:
- Planetary hour
- Recent reading pattern (card frequency)
- Category context
- Lion vs fox recommendation (bold action vs patient positioning)

Output: "Fortuna is 60% favorable. Recent pattern says tide is turning. Act now or wait. Risk: [contextual]."

### 4. The Blush Tracker — Seneca, Letter 87
After each reading, ask: "On a scale of 1-5, how much did you RESIST what the cards says?"

Over time: Blush Profile — categories and card types where user has the biggest gap between intellectual understanding and embodied acceptance.

"You keep resisting Death in career readings. That's your blush. What are you actually afraid of losing?"

### 5. Designed Desire Engine — Lao Tzu + Nietzsche + Machiavelli
Diagnostic: "If nobody ever knew you achieved it, would you still want it?"
- Yes → Mastery desire. Dyrne gives the working.
- No → Status desire. Dyrne names it without judgment, adjusts approach.

### 6. The Sixfold Culculating Point — Clausewitz + Sun Tzu + Seneca + Marcus + Nietzsche + Epictetus
Detect when continuing becomes self-destructive:
- Same question, same cards, 3+ times → Sun Tzu: don't reinforce failure
- Checking planetary hours obsessively → Seneca: leisure misapplied
- All readings in one category → Nietzsche: one virtue to your detriment
- Asking for validation, not insight → Marcus: externals not yours
- >30 min without acting → Epictetus: knowledge without practice = nothing

Intervention: "You've been checking for 40 minutes. The answer isn't in here."

### 7. Eternal Recurrence Filter — Nietzsche, Zarathustra
Before major decision readings: "If this same situation repeated exactly — same choice, same outcome, forever — would you still make it?"
- Yes → Authentic path
- No → Choosing from fear, not from self

### 8. Gratitude Inventory (Reverse) — Marcus Aurelius, Book I
First open of day: "Before you ask what you need, name three things the universe owes you nothing for. Not what you're thankful for. What you already HAVE that you didn't earn."

Seeds the day's operating frame. Shifts from lack to abundance before any reading.

## Build Priority Order
1. Four Gates onboarding (replaces current simple onboarding)
2. Operational Mode Detection (state machine in dyrne-mock + pattern analysis in Journal)
3. Blush Tracker (one question per reading, tracked over time)
4. Fortuna Assessment (enhances existing planetary hours tool)
5. Designed Desire Engine (diagnostic flow in chat)
6. Sixfold Culminating Point (usage pattern detection across app)
7. Eternal Recurrence Filter (decision card in chat flow)
8. Gratitude Inventory (morning prompt system)

## Design Constraint
NOT adding: daily horoscopes, spirit animals, crystal correspondences, zodiac compatibility scores, aura readings, past life regression. None supported by primary sources. None serve operative framework.

## Reference Files
- `/opt/data/_agent/workings/derivation-journey/MAGICK-DOCTRINE.md` — 31KB occult doctrine
- Stoic sources: Marcus Aurelius (Meditations), Seneca (Letters, Shortness), Epictetus (Discourses)
- Nietzsche: Zarathustra (Three Metamorphoses, Eternal Recurrence)
- Machiavelli: Prince (Fortuna, Fox/Lion, Armed Prophet)
- Lao Tzu: Tao Te Ching (Empty Vessel, Water, Designed Desire)
