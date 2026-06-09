# dyrne-mock.ts — API Reference

## generateResponse(message: string): DyrneResponse

Analyzes user message for intent keywords and returns an appropriate response.

### Response Types

**Tarot Draw** (triggered by: draw, card, spread, tarot, reading)
- Returns: `content` (interpretation), `toolCall` (tarot artifact with cards + spread), `quickReplies`
- Cards drawn randomly from 22 Major Arcana + pips
- Spread names: Single Card, Past·Present·Future, Situation·Challenge·Advice, The Cross, Five-Point Star
- Quick replies: "Draw again", "Tell me more about [card]", "Save to journal", "Check timing"

**Planetary Hours** (triggered by: timing, hour, planetary, now good, good time, when)
- Returns: `content` (hour advice), `toolCall` (planetary artifact), `quickReplies`
- Advice varies by planet and context (love/money/protection keywords)
- Quick replies: "Is now good for a working?", "Next good window"

**Chart/Astrology** (triggered by: chart, natal, mars, sun, moon, sign, transit)
- Returns: `content` (natal chart reading), `quickReplies`
- 4 rotating chart readings with natal chart language
- Quick replies: "Show me the full chart", "What should I work on?", "Check transits"

**Runes** (triggered by: rune, cast rune)
- Returns: `content` (coming soon message), `toolCall` (text artifact), `quickReplies`

**Spell/Working** (triggered by: spell, working, ritual, magic)
- Returns: `content` (coming soon message), `quickReplies`

**Numerology** (triggered by: numerolog, life path, number, personal year)
- Returns: `content` (6 numbers), `toolCall` (numerology artifact), `quickReplies`

**Generic** (fallback — 3 rotating responses)
- Pattern observations, philosophical questions, timing reminders
- Always returns `quickReplies`

### Response Shape
```typescript
interface DyrneResponse {
  content: string;           // Dyrne's message text
  toolCall?: {               // Optional inline artifact
    name: string;            // e.g. "Three-Card Spread"
    icon: string;            // e.g. "🃏"
    result: ToolResult;      // See below
  };
  quickReplies: Array<{      // Always present (min 2-4)
    id: string;
    label: string;           // Display text on button
    message: string;         // Full message sent when tapped
  }>;
}
```

### ToolResult Types
```typescript
type ToolResult =
  | { type: 'tarot'; cards: { name: string; orientation: string; meaning: string }[]; spread: string }
  | { type: 'planetary'; current: { planet: string; symbol: string }; next: { planet: string; symbol: string; minutes: number } }
  | { type: 'numerology'; numbers: { label: string; value: string }[] }
  | { type: 'text'; text: string };
```

### getWelcomeMessage(): DyrneResponse
Returns the initial greeting shown on first load of a new thread.
