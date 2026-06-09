# Velum — Complete App Specification (Current)
> Session: 2026-06-21. This is the definitive spec at this point in time.

## What It Is
An agentic AI platform disguised as a tarot app. You talk to Dyrne. Dyrne uses tools. Results appear as cards in conversation. The chat IS the interface.

**The paradigm:** MORANDI — AI wrapper first, features built ONTO the AI.

## TECH STACK
- Expo SDK 53, React Native 0.77
- Web target (static build via `npx expo export --platform web`)
- AsyncStorage (localStorage fallback on web)
- CSPRNG via Web Crypto API (patched expo-crypto fallback)
- No backend — all AI mocked via `dyrne-mock.ts`

## NAVIGATION — 5 Tabs (Chat is HOME)

### 1. Chat (HOME)
- Streaming text animation (character-by-character)
- Tool call cards inline (tarot spreads, planetary hours, numerology)
- Quick reply buttons after each response
- Thread persistence (AsyncStorage, multiple conversations)
- Thread list view (switch between conversations)
- Context bar showing live planetary hour
- Save-to-journal button on tool calls
- Typing indicator with bouncing dots

### 2. Journal
- Category filter bar (8 categories, horizontal scrollable chips)
- Pattern analysis card (top recurring cards, reversal rate)
- Expandable reading cards with full card meanings
- Outcome tracking per reading
- Color-coded by category

### 3. Draw
- Category picker (8 life areas)
- Question input (optional)
- Spread selector (1-card, 3-card P/P/F, 5-card Cross)
- CSPRNG shuffle (Web Crypto API)
- Card flip with CardArt component
- Dyrne's synthesis (headline + body + advice)
- Auto-saves to journal with category

### 4. Tools (8-tool grid)
- Runes: Elder Futhark, 4 spreads, upright/reversed
- I Ching: three coin method, 30/64 hexagrams currently (INCOMPLETE)
- Numerology: Life Path, Expression, Soul Urge, Personality, Personal Year
- Gematria: English Ordinal + Reduced (HEBREW/GREEK/AGRIPPA PLACEHOLDER)
- Planetary Hours: live calculation
- Seed Key: placeholder
- Physical Spread: placeholder
- Sigil Generator: placeholder

### 5. Court (placeholder)
- Dyrne entity card
- Coming soon features list

### 6. Profile
- Seed key display
- Birth data entry
- Settings

## DATA ASSETS

### Tarot Cards (`src/data/cards.ts` — 867 lines, 33KB)
- 22 Major Arcana: upright/reversed meanings, keywords, Futhorc correspondences
- 56 Minor Arcana: same structure
- All meanings: second person, plain English, "meaning first"

### CardArt Component (`src/components/CardArt.tsx` — 228 lines)
- Text-based card rendering (no images needed)
- Roman numerals, suit symbols, gold accents
- 3 sizes: small (56×84), medium (72×108), large (120×180)
- Reversed support (180° rotation, red border)
- Card back for draw animation
- Corner ornaments, suit colors

### Runes (`src/utils/rune-casting.ts` — 152 lines)
- 24 Elder Futhark runes with meanings, reversed meanings, elements, poet lines
- 4 spreads: Single, Norn (3), Cross (5), Nine Worlds (9)
- CSPRNG via Web Crypto API

### I Ching (`src/utils/iching.ts` — 74 lines)
- 30 of 64 hexagrams (NEEDS COMPLETION)
- Three coin method with changing lines
- Transformed hexagram calculation
- Meanings too terse — needs expansion

### Numerology (`src/utils/numerology.ts`)
- Life Path, Expression, Soul Urge, Personality, Personal Year
- Master number detection, karmic debt detection
- Full calculation engine

## COLOR SYSTEM
```
Background: #0a0a0f    Surface: #12121a    Card: #1a1a2e
Border: #1e1e2e        Text: #e8e6e3       Muted: #8a8a8a
Gold (accent): #c9a84c  Red (warning): #8b2252
```

## SUIT COLORS
- Wands (fire): #c9a84c gold
- Swords (air): #7eb8da blue
- Cups (water): #6b8e7b green
- Pentacles (earth): #b8860b dark gold

## BUILD STATUS (2026-06-21)

### ✅ Complete
- Chat screen (730 lines): streaming, tool cards, quick replies, threads, save-to-journal
- Mock AI engine (dyrne-mock.ts): 6+ response types
- Navigation: 5-tab, Chat as HOME
- Journal: category filters, pattern analysis, expandable cards
- Draw screen: category picker, spread selector, CardArt, synthesis
- CardArt component: text-based, 3 sizes, reversed, card back
- Tarot card data: 78 cards, full meanings
- Runes: 24 runes, 4 spreads, CSPRNG
- Numerology: full engine
- CSPRNG patches: Web Crypto API fallback
- Project AGENTS.md for AI agents
- `saveToJournal.ts` utility for saving tool calls to journal

### ⚠️ Partial (needs work)
- I Ching: only 30/64 hexagrams, meanings too terse
- Gematria: only English Ordinal/Reduced, needs Hebrew/Greek/Agrippa
- Mock AI: hardcoded responses (not personalized to user's actual chart/data)
- CourtScreen: placeholder only
- ProfileScreen: basic, needs real functionality
- 5 tool screens: stub screens exist but lack depth

### ❌ Not Built
- Real AI backend (needs API key)
- Natal chart calculation engine
- Spell Builder
- Servitor Builder
- Living Grimoire
- Push notifications
- Visual identity pass (still default Expo styling)
- App store submission (iOS/Android native)
- 8 occult features from primary sources (see `references/occult-features-from-sources.md`)

## LATEST BUILD
- Bundle: 511KB JS, compiles clean
- Git: 5+ commits on latest branch
- Server: `http://127.0.0.1:9877/` (local only — localtunnel down)
- Build command: `npx expo export --platform web`
- Serve command: `cd dist && npx http-server -p 9877 --cors -s`

## BLOCKING QUESTIONS (need Brandon)
1. AI backend provider (OpenRouter? Anthropic direct?)
2. Backend hosting (same VPS? separate?)
3. Tarot card images (generate? commission? public domain?)
4. Astrology calculation (Swiss Ephemeris? API?)
5. Auth approach (anonymous? email?)
6. Monetization (freemium? subscription?)
7. Push notifications (Expo? Firebase?)
8. Encryption for user data

## KEY RULES
- Never use Python http.server on VPS (hangs silently)
- Never use port 3000 (blocked)
- Always use port 9877
- Always use `npx http-server` (Node.js, not Python)
- One feature at a time: Research → Design → Build → Polish → Gate → Next
- All 7 quality checks must pass before moving on
