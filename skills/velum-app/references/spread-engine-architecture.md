# Spread Engine Architecture — Velum v0.4

## Problem
The pre-v0.4 reading system concatenated card names with generic templates:
> "The Fool from your past is feeding into The Tower in your present."

This told the user nothing about what The Fool *means* in the "past" position vs. any other position, or how the two cards actually relate.

## Solution: Positional Semantics

Each spread position has a **role** — not just a label. The role is a semantic operator that transforms the card's base meaning through a specific lens.

### How It Works

1. **Card lands in position** → position has a role (e.g., `foundation`, `friction`, `vector`)
2. **Role selects a lens function** → the card's upright/reversed meaning gets wrapped with position-specific context
3. **Synthesis engine reads all position pairs** → generates: narrative arc, elemental analysis, reversed patterns, Major Arcana weight

### Position Roles (20 total)

| Role | What it does |
|------|-------------|
| `self` | Describes the querent's current state |
| `foundation` | What's underneath, the root condition |
| `friction` | What's acting against, the resistance |
| `vector` | Where it's heading, the momentum |
| `past` | What brought you here |
| `future` | What's emerging |
| `advice` | What to do about it |
| `external` | Outside forces at play |
| `inner` | Unconscious material, what's beneath the surface |
| `above` | Aspiration, what you're reaching for |
| `below` | Hidden ground, what you're standing on |
| `crossing` | The main obstacle or challenge |
| `crown` | The lesson or gift within the difficulty |
| `outcome` | The result if the path continues |
| `bond` | What connects (relationship spreads) |
| `challenge` | What tests the connection |
| `identity` | How you see yourself |
| `perception` | How the other/outside sees this |
| `synthesis` | The whole, what it all adds up to |
| `single` | No position modifier (standalone card) |

### Spread Definitions (7 spreads)

Each spread definition includes: positions with roles, layout hints (physical placement), and elemental associations.

Key spreads:
- **Three Moments** (past→self→future): Linear time flow
- **The Descent** (below→crossing→above): Underworld journey arc
- **Situation Map** (self→foundation→friction→direction): 4-card situation analysis
- **The Bond** (self→perception→bond→challenge→outcome): Relationship reading
- **Celtic Cross** (10 positions): Full situation picture
- **Five-Pointed Star** (identity→friction→crown→inner→synthesis): Star formation

### Synthesis Output

The synthesis engine produces:
1. **Position-by-position readings** — each card's meaning filtered through its position lens
2. **Thematic arc** — the emotional/energetic movement from first to last card (based on orientation patterns)
3. **Narrative synthesis** — spread-type-specific narrative that weaves all positions together
4. **Meta analysis** — Major Arcana count, dominant element, reversed ratio interpretation

### Physical Spread Input

Users who do physical spreads can input their cards:
1. Select which spread they laid out
2. For each position: see position name/role/description → pick card from searchable list → choose upright/reversed
3. Selected cards shown as chips
4. Routes to Reading screen with full synthesis

### File Structure

- `src/utils/spread-engine.ts` — All spread definitions, position roles, lens functions, synthesis engine
- `src/utils/draw.ts` — CSPRNG drawing, re-exports from spread-engine, legacy SPREADS array
- `App.tsx` — Physical spread input screen, updated ReadingScreen using spread engine

### Key Types

```typescript
interface DrawnCard extends TarotCard {
  orientation: 'upright' | 'reversed';
  positionId: string;     // role-based ID like 'foundation', 'friction'
  positionName: string;   // display name like 'Foundation', 'Friction'
}

interface SpreadReading {
  spread: SpreadDefinition;
  positions: PositionReading[];
  synthesis: string;
  thematicArc: string;
  dominantElement: string | null;
  reversedRatio: string;
  majorArcanaCount: number;
}
```

### Import Chain

```
spread-engine.ts ← cards.ts (TarotCard, ALL_CARDS)
draw.ts ← spread-engine.ts (DrawnCard, SPREAD_DEFINITIONS, PositionDefinition)
storage.ts ← spread-engine.ts (DrawnCard)
App.tsx ← draw.ts (SPREADS, drawCards, generateReadingId, SPREAD_DEFINITIONS)
         ← spread-engine.ts (generateSpreadSynthesis, SpreadReading, ALL_CARDS, TarotCard, DrawnCard)
```

**Important**: `DrawnCard` comes from `spread-engine.ts`, NOT `draw.ts`. The old `position: string` field no longer exists — use `positionId`/`positionName`.
