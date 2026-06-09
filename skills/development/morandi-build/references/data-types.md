# Data Type Property Reference

## TarotCard (`src/data/cards.ts`)
```typescript
interface TarotCard {
  id: number;
  name: string;
  arcana: string;
  suit?: string;
  number: number;
  upright: string;    // ← use this for upright meaning
  reversed: string;   // ← use this for reversed meaning
  keywords: string[];
  futhorc?: string;
}
```
**Access pattern:** `card.orientation === 'reversed' ? card.reversed : card.upright`

## DrawnCard (`src/utils/spread-engine.ts`)
Extends TarotCard with:
```typescript
interface DrawnCard extends TarotCard {
  orientation: 'upright' | 'reversed';
  positionId: string;
  positionName: string;
}
```

## Rune / CastRune (`src/data/futhorc.ts`, `src/utils/rune-casting.ts`)
```typescript
interface Rune {
  name: string;
  position: number;
  meaning: string;           // ← upright meaning
  reversedMeaning: string;   // ← reversed meaning
  element: string;
  poetLine: string;
}
interface CastRune extends Rune {
  isReversed: boolean;
  position_name: string;
  faceUp: boolean;
}
```
**Access pattern:** `rune.isReversed ? rune.reversedMeaning : rune.meaning`

## FullGematriaResult (`src/utils/gematria.ts`)
```typescript
interface FullGematriaResult {
  hebrew?: GematriaResult;
  hebrewReduced?: GematriaResult;
  greek?: GematriaResult;
  agrippa?: GematriaResult;
  englishOrdinal?: GematriaResult;
  englishReduced?: GematriaResult;
  allValues: number[];
  crossings: string[];
}
interface GematriaResult {
  system: string;
  value: number;
  breakdown: { letter: string; value: number }[];
  reduced?: number;
}
```

## NumerologyProfile (`src/utils/numerology.ts`)
```typescript
interface NumerologyProfile {
  lifePath: number;
  expression: number;
  soulUrge: number;
  personality: number;
  maturity: number;
  bridge: number;
  karmicDebts: number[];
  masterNumbers: number[];
  arcana: string;        // ← tarot correspondence for life path
  personalYear: number;
  personalMonth: number;
  personalDay: number;
}
```

## Reading (`src/utils/storage.ts`)
```typescript
interface Reading {
  id: string;
  date: string;
  question: string;
  spreadId: string;
  spreadName: string;
  cards: DrawnCard[];
  interpretation?: string;
  notes?: string;
  outcome?: string;
  outcomeRating?: number;
  outcomeDate?: string;
  tags?: string[];
  category?: string;
  isFavorited?: boolean;
}
```

## SpreadDefinition (`src/utils/spread-engine.ts`)
```typescript
interface SpreadDefinition {
  id: string;
  name: string;
  description: string;
  positions: PositionDefinition[];
  layoutHint?: string;
}
// Available spreads: 'single', 'three-moment', 'descent', 'situation', 'relationship', 'celtic-cross', 'five-pointed'
```

## Hexagram / IChingReading (`src/utils/iching.ts`)
```typescript
interface Hexagram {
  number: number;
  name: string;
  chinese: string;
  text: string;
  meaning: string;
}
interface IChingReading {
  primary: Hexagram;
  changing: number[];    // line numbers that changed
  becomes?: Hexagram;    // resulting hexagram
}
```
