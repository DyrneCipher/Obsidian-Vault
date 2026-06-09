# Post-Rebuild Type Drift: Detection and Fix Patterns

## Pattern Name

**API-Contract Drift After Full Rebuild**

## When It Occurs

After catastrophic data loss when the project is rebuilt from scratch (from context/memory/spec rather than from existing source). Multiple files are recreated simultaneously, and the contracts between layers silently diverge.

## Root Cause

When recreating many files from context, the agent holds all the "shape" of the code but the details drift:
- Function signatures in the API layer get redefined slightly differently
- Callers are recreated with the old (wrong) calling convention
- Types are recreated with slightly different field names
- Generic function names (generateProfile, drawCards) get different parameter shapes than what existed before

## Hallmarks (The Smell)

- Multiple files have the SAME type of bug (e.g., two screens calling generateProfile({obj}) instead of generateProfile(arg1, arg2))
- Property access uses wrong field names (.arcana vs .lifePathArcana, .orientation vs .reversed)
- Wrong function variant called (sendMessage when sendMessageStream is needed)
- Compile succeeds but runtime fails (TypeScript any[] masks the type mismatch)
- Math.random() where CSPRNG should be (discipline constraint lost in recreation)

## Systematic Detection

### Step 1: Map the API Surface

After any full rebuild, BEFORE declaring done:
- grep all export signatures in utils/
- grep all imports of those functions in screens/

### Step 2: Cross-Check Call Sites Against Definitions

For EACH exported function that has callers:
1. Read the function signature
2. Read EVERY call site
3. Verify: argument count, argument types, return type usage

Focus especially on:
- Functions with generic names (generateX, drawX, calculateX)
- Functions where the signature changed recently
- Functions that call other functions (composition chains)

### Step 3: Verify Type Field Names

For EACH type that crosses a file boundary:
1. Read the interface definition
2. Read every property access on that type
3. Verify field names match exactly

## Prevention

When rebuilding from scratch, DO NOT create all files independently. Instead:
1. Create the API/utils layer FIRST — lock function signatures
2. Create type/interface definitions FIRST — lock field names
3. Then create callers — copy-paste the EXACT signatures from the source

The discipline: callers must be written against the actual source, not from memory.

## Case Study: Dyrne Terminal (2026-06-02)

After 40+ files recreated from context after data loss, 7 bugs from same root cause:

1. ProfileScreen + ToolNumerology: generateProfile({fullName, birthDate}) → generateProfile(name, date)
2. ProfileScreen + ToolNumerology: prof.arcana → prof.lifePathArcana
3. ToolDraw: drawCards(spId, sp.positions.length, rev) → drawCards(spId, question, rev)
4. ToolDraw: Manual PositionReading construction → use generatePositionReading()
5. ChatScreen: sendMessage(msg, history, undefined, cb) → sendMessageStream(messages, onToken, done)
6. JournalScreen: c.orientation === 'reversed' → c.reversed
7. draw.ts: Math.random() for reversal → secureRandomInt(10) < 3

All from API contracts drifting during bulk recreation.
