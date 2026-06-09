# Cross-File Type Audit — June 2026

Session where all 20 screens were audited and 10+ cross-file type bugs found.

## Bugs Found and Fixed

### ChatScreen.tsx
- **sendMessage called with 4 args** — `sendMessage(msg, history, undefined, onToken)` but `sendMessage(messages, config?)` takes 2. Fixed: use `sendMessageStream(messages, onToken, done)`.
- **getAIStatus() called synchronously** — `const ai = getAIStatus()` is a Promise, not a result. In JSX, `ai.configured` was always undefined. Fixed: `useState` + `useEffect` with `.then()`.

### ToolDraw.tsx
- **drawCards() called with wrong args** — `drawCards(spId, sp.positions.length, rev)` passing string + number + boolean, but function expected `(spreadId: string, question: string, allowReversed: boolean)`. The number was being passed as the question.
- **PositionReading constructed manually** — `filteredMeaning: card.orientation==='reversed' ? card.reversed : card.upright` but `TarotCard` has no `.orientation`. Fixed: use `generatePositionReading()`.
- **generateSpreadSynthesis called wrong** — `generateSpreadSynthesis(sd, prs)` passing SpreadDefinition + PositionReading[], but function expects `(DrawnCard[], string, string)`.

### draw.ts
- **drawCards signature mismatch** — originally `(spread: SpreadDefinition, question, allowReversed)` but screens called with `(spreadId, numCards, allowReversed)`. Fixed: changed signature to accept `spreadId: string`, look up spread internally.
- **Math.random() for reversal** — ironic given CSPRNG emphasis. Fixed: `secureRandomInt(10) < 3`.

### ProfileScreen.tsx
- **generateProfile({fullName, birthDate})** — called with object, but function takes `(name: string, birthDate: string)`. Fixed: `generateProfile(d.name, d.birthdate)`.
- **prof.arcana** — property doesn't exist on `NumerologyProfile`. Correct name: `prof.lifePathArcana`.
- **isConfigured() in JSX** — same async sync bug as ChatScreen.

### ToolNumerology.tsx
- Same `generateProfile` object-vs-args bug.
- Same `prof.arcana` → `prof.lifePathArcana` bug.

### JournalScreen.tsx
- **c.orientation==='reversed'** — `DrawnCard` has `reversed: boolean`, not `orientation: string`. Fixed: `c.reversed`.

### ToolPlanetaryHours.tsx
- **Missing TouchableOpacity import** — used in JSX but only imported `{View, Text, ScrollView, StyleSheet}`.

### ToolPhysicalSpread.tsx
- **DrawnCard type mismatch** — created hybrid `{...card, orientation, positionId, positionName}` which doesn't match `DrawnCard = {card, reversed, positionIndex}`. Fixed: proper `{card, reversed, positionName}` type.
- **Result rendering** — `c.name` and `c.orientation==='reversed'` on hybrid object. Fixed: `c.card.name` and `c.reversed`.

## Audit Methodology

1. Read every screen file (20 screens)
2. For each import from utils, read the util file
3. Compare: what the screen CALLS vs. what the function EXPORTS
4. Check property access: does the type actually have that field?
5. Check async/sync: is an async function called synchronously?
6. Rebuild: `npx expo export --platform web --output-dir dist`
7. Commit and push each fix set

## Pattern: Function Signature Drift

The most recurring bug class: screens calling utility functions with arguments from an older API that changed. The bundler doesn't catch this because JS silently ignores extra args and TypeScript isn't enforced at runtime in Metro.

**Prevention:** When changing a util function signature, grep all call sites immediately:
```bash
grep -rn "functionName" src/screens/
```
