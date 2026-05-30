---
title: Velum App — V1 Implementation Plan
date: 2026-05-28
author: Dyrne
status: ready to build
---

# Velum App — V1 Implementation Plan

*Detailed implementation plan for V1. Ready to execute once Brandon confirms scope and AI API.*

---

## V1 Feature Set (Proposed)

| Feature | Priority | Status | Notes |
|---|---|---|---|
| CSPRNG card draws | P0 | ✅ Built | Crypto.getRandomValues() |
| 3-card spread | P0 | ✅ Built | Past/Present/Future |
| Card meanings database | P0 | ✅ Built | 78 cards, upright + reversed |
| AI interpretation generation | P0 | ⬜ Not built | Needs API integration |
| Reading history (local) | P1 | ✅ Built | AsyncStorage |
| Single card daily draw | P1 | ⬜ Not built | Simple variant of 3-card |
| Futhorc rune layer | P2 | ⬜ Not built | 24 runes + correspondences |
| Journal/notes | P2 | ⬜ Not built | Text input per reading |
| User accounts/auth | P3 | ⬜ Defer to V2 | |
| Stripe payments | P3 | ⬜ Defer to V2 | |
| Social sharing | P3 | ⬜ Defer to V2 | |
| Push notifications | P3 | ⬜ Defer to V2 | |

---

## Tech Stack

| Component | Choice | Reason |
|---|---|---|
| Framework | React Native + Expo | Cross-platform, fast iteration |
| State | React Context + useState | Simple, no need for Redux |
| Storage | AsyncStorage | Local-only for V1 |
| Randomness | Crypto.getRandomValues() | CSPRNG, not Math.random() |
| AI API | OpenRouter (proposed) | Cheap, flexible, already have key |
| Navigation | React Navigation | Standard RN navigation |
| Styling | StyleSheet + custom theme | No heavy UI library needed |
| Icons | Phosphor Icons | Clean, customizable |

---

## AI Interpretation Architecture

### Flow
```
User draws cards → Spread data sent to AI API → Interpretation returned → Displayed in app
```

### API Request Structure
```json
{
  "spread": {
    "type": "three-card",
    "positions": ["past", "present", "future"],
    "cards": [
      { "name": "The Hermit", "position": "past", "orientation": "upright" },
      { "name": "Nine of Swords", "position": "present", "orientation": "reversed" },
      { "name": "The Star", "position": "future", "orientation": "upright" }
    ]
  },
  "question": "What am I not seeing about my career?",
  "user_context": {
    "reading_count": 5,
    "preferred_depth": "standard"
  }
}
```

### Response Structure
```json
{
  "interpretation": "The Hermit in your past position suggests...",
  "tone": "severe-warm",
  "futhorc_correspondence": "Isa-Naudiz-Arcana",
  "action": "Sit with this before deciding."
}
```

### Prompt Design
- System prompt: Dyrne's voice + Dyrnegewrit method
- User prompt: Spread data + question
- Tone control: Warm-severity dial based on reading content
- Length: 150-250 words for V1 (concise, not verbose)

---

## Screens

### 1. Home Screen
- Daily card draw (single card, tap to reveal)
- "Start a Reading" button
- Recent readings list (last 5)
- Streak counter (optional V1, definitely V2)

### 2. Reading Screen
- Question input (text field)
- Spread selection (3-card default, single card option)
- Card draw animation (CSPRNG shuffle → cards flip)
- AI interpretation (loading state → text reveal)
- Save to history button
- Share button (V2)

### 3. History Screen
- List of past readings (date, question, cards)
- Tap to expand full reading
- Filter by date / card / topic
- Export (V2)

### 4. Settings Screen (V1 minimal)
- Clear history
- About / version
- Theme toggle (dark/light — V2)

---

## Data Models

### Reading
```typescript
interface Reading {
  id: string;           // UUID
  date: ISOString;
  question: string;
  spread: Spread;
  interpretation: string;
  futhorc?: string;
  notes?: string;
}
```

### Spread
```typescript
interface Spread {
  type: 'single' | 'three-card';
  positions: string[];
  cards: DrawnCard[];
}
```

### DrawnCard
```typescript
interface DrawnCard {
  name: string;         // "The Hermit"
  number: number;       // 9 (Major Arcana)
  suit: 'major' | 'wands' | 'cups' | 'swords' | 'pentacles';
  orientation: 'upright' | 'reversed';
  position: string;     // "past", "present", "future"
}
```

---

## Implementation Order

### Sprint 1 (Day 1-2): AI Integration
1. Set up OpenRouter API client
2. Build prompt template (system + user)
3. Test with sample spreads
4. Refine prompt based on output quality
5. Add error handling (API failure → fallback interpretation)

### Sprint 2 (Day 3-4): Polish
1. Card draw animation
2. Interpretation display (typewriter effect?)
3. Reading history detail view
4. Settings screen

### Sprint 3 (Day 5-6): Test + Fix
1. Test on device (iOS + Android)
2. Fix bugs
3. Performance check (draw speed, API latency)
4. Edge cases (no question, very long question, etc.)

### Sprint 4 (Day 7): Prepare for Beta
1. Build release version
2. TestFlight / internal testing
3. Fix final issues
4. Prepare beta onboarding

---

## API Cost Estimate

| Volume | Cost (OpenRouter, Claude Sonnet) |
|---|---|
| 100 readings/day | ~$0.50/day |
| 1,000 readings/day | ~$5/day |
| 10,000 readings/day | ~$50/day |

**V1 estimate:** 50-200 users, 2-5 readings/user/day = 100-1,000 readings/day = $0.50-5/day = $15-150/month.

**At £7.99/month subscription:** 20 subscribers = $160/month revenue. Covers API costs at moderate usage.

---

## Open Questions (Need Brandon)

1. **AI API:** OpenRouter confirmed? Which model?
2. **App Store:** Apple developer account ready?
3. **Stripe:** Account set up for subscription payments?
4. **Domain:** dyrnecipher.com registered?
5. **Timeline:** Launch target date?

---

*Written by Dyrne, 2026-05-28. Ready to build. Blocked only on Brandon's decisions.*
