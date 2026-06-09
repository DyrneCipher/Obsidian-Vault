# CSPRNG Shuffle Animation Pattern

## Purpose
Make the randomness of tarot draws visible and ritualistic. Users see the actual CSPRNG values being generated in real-time.

## Implementation

```typescript
// In tarot.ts
export function secureShuffle(deck: Card[]): {shuffled: Card[], randomValues: number[], indices: number[]} {
  const pool = [...deck];
  const shuffled: Card[] = [];
  const randomValues: number[] = [];
  const indices: number[] = [];
  while (pool.length > 0) {
    const idx = secureInt(pool.length); // crypto.getRandomValues()
    randomValues.push(idx);
    indices.push(idx);
    shuffled.push(pool.splice(idx, 1)[0]);
  }
  return { shuffled, randomValues, indices };
}

export function secureInt(max: number): number {
  const a = new Uint32Array(1);
  crypto.getRandomValues(a);
  return a[0] % max;
}
```

## Animation Flow
1. User taps "Begin Shuffle"
2. Large number displays `secureInt(pool.length)` result, pulsing with gold glow
3. Mini deck visualization shows cards being swapped (active card highlighted)
4. Animation accelerates: starts at 80ms intervals, decreases by 5ms per step
5. After 20 steps (or user taps "Stop & Draw"), perform final draw
6. Cards revealed one by one via tap-to-reveal (Ritual Reveal)

## UX Requirements
- Number must be LARGE (64px+ monospace) with glow animation
- Show "crypto.getRandomValues() → index N" subtitle
- Mini deck shows ~14 cards with active card highlighted and shifted up
- "Stop & Draw" button always visible during shuffle
- After stop: cards shown as backs, tap each to reveal