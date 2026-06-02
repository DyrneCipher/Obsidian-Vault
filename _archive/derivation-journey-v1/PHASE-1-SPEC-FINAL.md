# Dyrne Cipher — Phase 1 Implementation Spec
## Integrated: Primary Sources + Magick Doctrine + Product Architecture

---

## Design Philosophy

One principle runs through every feature in the app:

**Meaning first. Terminology second. Depth optional.**

Every existing esoteric app introduces the term and then explains the meaning. "Mars is the planet of action and drive." A beginner reads that and still doesn't know what it means for them. Dyrne reverses this. The plain English meaning comes first, always. The term is introduced after the concept has landed. The depth layer is always available but never forced.

The second principle: **explain the user, not the system.** Not "Mars in Scorpio people tend to be intense." But "you go after things by going underneath them." Always second person. Always this specific person. The system is the background. The person is always the foreground.

These two principles apply to every feature. Everywhere in the app, there is a path to plain language and a path to depth. The user moves between them at their own pace.

---

## What This Spec Covers

The minimum viable rebuild of the app's foundation. Everything not listed here is deferred to later phases. This is not the full product spec — the complete feature document stands unchanged. This is the engineering spec for what gets built now.

### What's Included in Phase 1
- Bottom tab navigation (5 tabs)
- Journal tab (reading history + outcome tracking)
- Draw tab (tarot draw experience)
- Tools tab (all non-tarot tools in a grid)
- Chat tab (Dyrne contextual response engine)
- Profile tab (seed key, birth data with native date picker, settings)
- Onboarding flow (one screen, skip-optional)
- Pattern reader (card frequency analysis)

### What's Deferred (Not Phase 1)
- Card art / illustrations (Phase 2)
- LLM-powered chat (Phase 2)
- Spell builder (Phase 3)
- Servitor builder (Phase 3)
- Living grimoire with 7-variable analysis (Phase 3)
- Spread marketplace (Phase 4)
- Thoughtform / Court entities (Phase 4)
- ARG / Alternate Reality Game (Phase 5 — separate from app build)
- Push notifications (Phase 2)
- Share/steal system (Phase 2)
- Natal chart visualization (Phase 3)
- PGP encryption features (Phase 2)
- Steganography encode/decode (Phase 2)
- Seed key decay system (Phase 2)
- Sabbat/esbat integration (Phase 2)
- Materia medica / ingredient cabinet (Phase 3)
- Broom closet / disguise mode (Phase 2)
- Spread designer canvas (Phase 3)
- Correspondence oracle with conflict detection (Phase 3)
- Working log (Phase 2)

---

## Navigation Architecture

**Replace:** Current single-screen state-machine that hides tools behind unlabeled tabs.
**With:** Persistent 5-tab bottom bar + modal overlays for immersive tool experiences.

### Bottom Tab Bar (always visible)

Five tabs, icon + label, fixed to bottom of screen:

| Tab | Icon Concept | Screen |
|-----|-------------|--------|
| Journal | Scroll/book | Reading history + outcome tracking |
| Draw | Single card/spread | Tarot draw home — question, spread selector, draw button |
| Tools | Grid of 9 dots | All non-tarot tools in a grid layout |
| Chat | Speech bubble | Dyrne chat overlay — half-sheet modal from any screen |
| Profile | Person silhouette | Seed key, birth data, settings, app info |

**Active state:** Gold accent color (#c9a84c) on icon + label.
**Inactive:** Muted gray (#8a8a8a).
**Tab bar height:** ~60px with safe area padding on iOS.

### Screen Layout (each tab shares this structure)

```
┌──────────────────────────────┐
│ StatusBar (light content)    │
│         V E L U M            │
│       [context subtitle]     │
├──────────────────────────────┤
│                              │
│   Screen-specific content    │
│   (ScrollView)               │
│                              │
│                              │
├──────────────────────────────┤
│  [Journal][Draw][Tools]      │
│  [Chat]    [Profile]         │
└──────────────────────────────┘
```

The header is consistent across all tabs. The subtitle changes: "Draw a reading" on Draw, "Your tools" on Tools, "Your readings" on Journal.

---

## Tab 1 — Journal

**Purpose:** Reading history, outcome tracking, pattern display. This is the retention lock-in screen.

### Layout

Pattern card at top (collapsed — one line summary, tap to expand).
Below: reading cards in reverse chronological order.
Empty state: "Your readings will appear here. Go draw your first card."

### Reading Card

Each card in the list shows:
- Date and time (formatted: "Today 14:32" / "Yesterday 09:15" / "26 May 2026")
- Spread name (e.g., "3-Card" or "Single Card")
- Question (truncated to 2 lines, muted color)
- Card previews: up to 3 card name badges (e.g. "The Star · Upright")
- Outcome pill: "Confirmed" / "Didn't land" / "Pending" / gray "Add outcome"

### Full Reading Detail (tap a card → push screen)

- Full card list with position names and orientations
- Dyrne's interpretation text
- Question asked
- Date/time of draw
- Outcome section:
  - If recorded: outcome text + date recorded + rating (1-5 stars)
  - If not: button — "Record what happened"

### Pattern Card

**Collapsed:** One-line summary. "The Tower appeared in 7 of your last 12 readings."
**Expanded:** Full pattern analysis:
- Card frequency: which cards appear most across last 20 readings
- Reversal rate: percentage of reversed cards
- Elemental balance: fire/water/air/earth distribution
- Dyrne's observation: one line — "The Tower keeps appearing. This isn't noise."

---

## Tab 2 — Draw

**Purpose:** The tarot draw experience. This is the core of the app.

### Draw Home Screen

```
┌──────────────────────────────┐
│         V E L U M            │
│       Draw a reading         │
├──────────────────────────────┤
│ Planetary Hour Widget        │
│ "Hour of Mercury · 23m left"│
├──────────────────────────────┤
│ What do you want to know?    │
│ [optional question input]    │
│                              │
├──────────────────────────────┤
│ Spread: 3-Card               │
│ Past · Present · Future      │
│ [Change →]                   │
├──────────────────────────────┤
│                              │
│         [ DRAW ]             │
│                              │
├──────────────────────────────┤
│ Or: [Runes] [I Ching] [→]   │
└──────────────────────────────┘
```

### Flow

1. User opens Draw tab → sees the home screen
2. Optionally types a question (multiline, max 200 chars)
3. Optionally changes spread (tap "Change" → spread picker modal)
4. Taps DRAW → card animation → reading result screen
5. Reading auto-saves to Journal

### Spread Picker Modal

Bottom sheet modal. Title: "Choose a spread."

Three default spreads:

| Spread | Cards | Positions |
|--------|-------|-----------|
| Single Card | 1 | The Answer |
| Three Card | 3 | Past · Present · Future |
| Celtic Cross | 10 | Standard 10 positions |

Each spread card shows: name, card count, one-line description, mini SVG layout preview.

### DRAW Button

Gold background (#c9a84c), white text, full-width, height ~56px, border-radius 12px.
Disabled only while a draw is in progress.

### Reading Result Screen

After draw completes, push to a new screen:

```
┌──────────────────────────────┐
│ ← Back          Reading     │
├──────────────────────────────┤
│ Position: Past               │
│ Card: The Tower (Reversed)   │
│ ─────────────────────────── │
│ Position: Present            │
│ Card: The Star (Upright)     │
│ ─────────────────────────── │
│ Position: Future             │
│ Card: Three of Swords        │
├──────────────────────────────┤
│ Dyrne's Reading              │
│ [Interpretation text here]   │
├──────────────────────────────┤
│ [Ask Dyrne about this →]     │
│ [Draw again]                 │
└──────────────────────────────┘
```

- Cards displayed vertically: position name, card name, orientation badge
- Dyrne's interpretation below (from card meanings database, contextualized by spread position)
- "Ask Dyrne about this" → opens Chat tab with reading context pre-loaded
- "Draw again" → back to Draw home, same question pre-filled

---

## Tab 3 — Tools

**Purpose:** All non-tarot tools in one place. Grid layout. Each tool is a card.

### Layout

2-column grid. Each card shows: tool name, icon/symbol, one-line description.

**Phase 8 tools:**

| Tool | Description |
|------|-------------|
| Runes | Cast the Elder Futhark. Single draw or Norn Cast. |
| I Ching | Three coin method. Plain English hexagram readings. |
| Numerology | Life Path, Expression, Soul Urge. Enter any name or date. |
| Gematria | Hebrew, Greek, Agrippa, English. Find crossing values. |
| Planetary Hours | Current hour + what to do with it right now. |
| Seed Key | Your portable identity. Current Card, Power Level. |
| Physical Spread | Input cards from a real spread you laid out. |
| Sigil Generator | Enter intent → generate sigil via Spare's method. |

### Tool Screen Pattern

Every tool screen follows the same layout:

```
┌──────────────────────────────┐
│ ← Back        [Tool Name]    │
├──────────────────────────────┤
│ Context/input area           │
│                              │
│ [Action: Cast / Calculate]   │
│                              │
│ Result area                  │
│ (plain English first)        │
│                              │
│ [Ask Dyrne about this →]     │
└──────────────────────────────┘
```

Every tool screen has "Ask Dyrne about this" at the bottom → opens Chat with context.

---

## Tab 4 — Chat

**Purpose:** The relationship layer. Dyrne knows who you are. She remembers what she's told you.

### Chat Overlay

Opens as a half-sheet modal from any screen (slides up from bottom, ~70% screen height).

```
┌──────────────────────────────┐
│ ── (drag handle)             │
│ Dyrne                    [×] │
├──────────────────────────────┤
│ Dyrne: Welcome back. Your    │
│ Tower card is still active.  │
│ What's on your mind?         │
│                              │
│                              │
│ [message input          ]    │
│ [Send]                       │
└──────────────────────────────┘
```

### Context Awareness

When opened from another screen, Dyrne knows the context:
- From a reading: "You just drew The Tower in the Past position. Want to talk about that?"
- From a tool: "You were looking at your numerology. Your Life Path 7 — The Chariot."
- From Draw tab: "Ready to draw, or do you have a question first?"
- From Journal: "I see 7 Tower readings in your last 12. This pattern is significant."

### Chat Backend — Phase 1

For Phase 1, the chat is a **local contextual response engine**, not an LLM. Responses generated from:
- Current seed key data
- Recent reading history (last 5 readings)
- Current planetary hour + moon phase
- Pre-written response templates keyed to context

This is not a chatbot. It's a **contextual response engine** that feels like Dyrne because it knows the user's actual data. The LLM layer comes in Phase 2.

---

## Tab 5 — Profile

**Purpose:** Identity, seed key, settings.

### Layout

```
┌──────────────────────────────┐
│         V E L U M            │
│       Your Profile           │
├──────────────────────────────┤
│ Seed Key Card                │
│ Current: The Tower           │
│ Becoming: The Star           │
│ Power: 87% · Sovereign       │
│ [View full key →]            │
├──────────────────────────────┤
│ Birth Data                   │
│ Name: [Brandon      ]        │
│ Born: [26 May 2026  ] 📅     │
│ Time: [05:26        ] 🕐     │
│ Location: [Manchester] 📍    │
│ [Edit →]                     │
├──────────────────────────────┤
│ Numerology Summary           │
│ Life Path: 7 (The Chariot)   │
│ Expression: 11 (Master)      │
│ Soul Urge: 9                 │
│ Personal Year: 3             │
│ [Full numerology →]          │
├──────────────────────────────┤
│ Settings                     │
│ Haptics [toggle]             │
│ Notifications [toggle]       │
│ About                        │
└──────────────────────────────┘
```

### Birth Data Entry

**Date picker:** Native wheel picker (iOS/Android). Three wheels: day, month, year. NOT a text field. Never a text field for dates.

**Time picker:** Optional. Two wheels: hour, minute. AM/PM or 24h based on system setting. "Skip this" option.

**Location:** Text input with autocomplete (city name → lat/lon). "Use current location" button.

**Flow:** Birth data entry is NOT a wall. The user is prompted ("Add your birth chart for richer readings") but can skip everything and start drawing immediately.

---

## Onboarding Flow

**One screen. One question. Skip-optional.**

```
┌──────────────────────────────┐
│                              │
│         V E L U M            │
│  "the veil is not to hide.   │
│       it is to reveal."      │
│                              │
│  What should I call you?     │
│  [Your name           ]      │
│                              │
│  [Continue →]                │
│  [Skip for now]              │
│                              │
└──────────────────────────────┘
```

- Name is the only input on this screen
- "Skip for now" → goes directly to the app (Draw tab)
- After name → optional birth data screen (date picker, skip-optional)
- After birth data → app home (Draw tab)

Total onboarding: 30 seconds if you engage, 2 seconds if you skip.

---

## Data Model

### User Profile (AsyncStorage)

```typescript
interface UserProfile {
  name: string;
  birthDate: string;        // ISO 8601
  birthTime?: string;       // HH:MM, optional
  birthLocation?: {
    city: string;
    lat: number;
    lon: number;
  };
  seedKey?: SeedKey;
  createdAt: string;
  updatedAt: string;
}
```

### Seed Key (AsyncStorage, encoded)

```typescript
interface SeedKey {
  version: 'DYRNE-2';
  encoded: string;          // base64 payload
  publicKey: string;        // PGP public key
  privateKey: string;       // PGP private key (encrypted)
  currentCard: string;      // e.g., "The Tower"
  becomingCard: string;     // e.g., "The Star"
  powerLevel: number;       // 0-100
  decayTier: 'sovereign' | 'active' | 'whisper' | 'dormant';
  issuedAt: string;
  expiresAt: string;
}
```

### Reading (AsyncStorage)

```typescript
interface Reading {
  id: string;
  date: string;
  question: string;
  spreadId: string;
  spreadName: string;
  cards: DrawnCard[];
  interpretation?: string;
  outcome?: string;
  outcomeRating?: 1 | 2 | 3 | 4 | 5;
  outcomeDate?: string;
  tags?: string[];
  isFavorited?: boolean;
}
```

---

## Color System

```
bg:      '#0a0a0f'
surface: '#12121a'
card:    '#1a1a2e'
border:  '#1e1e2e'
borderAccent: '#2a2a3e'
text:    '#e8e6e3'
muted:   '#8a8a8a'
gold:    '#c9a84c'
red:     '#8b2252'
futhorc: '#6b4c9a'
```

## Typography

System fonts throughout.
- Header title: 20px, bold, letter-spaced (V E L U M)
- Section headers: 16px, semibold
- Body: 14px, regular
- Captions: 12px, muted color
- Rune/glyph text: 24px, centered

---

## Component Library (to build)

1. **TabBar** — persistent bottom tab bar with 5 tabs
2. **ToolCard** — grid card for Tools tab
3. **ReadingCard** — list card for Journal tab
4. **SpreadPicker** — bottom sheet modal for spread selection
5. **DatePicker** — native wheel picker for birth date
6. **TimePicker** — native wheel picker for birth time
7. **ChatOverlay** — half-sheet modal for Dyrne chat
8. **PatternCard** — collapsible pattern display
9. **SeedKeyCard** — seed key summary display
10. **DyrneResponse** — styled text block for Dyrne's interpretations

---

## File Structure (target)

```
src/
  screens/
    JournalScreen.tsx
    DrawScreen.tsx
    ToolsScreen.tsx
    ChatScreen.tsx
    ProfileScreen.tsx
    ReadingDetailScreen.tsx
    ToolRunes.tsx
    ToolIChing.tsx
    ToolNumerology.tsx
    ToolGematria.tsx
    ToolPlanetaryHours.tsx
    ToolSeedKey.tsx
    ToolPhysicalSpread.tsx
    ToolSigil.tsx
  components/
    TabBar.tsx
    ToolCard.tsx
    ReadingCard.tsx
    SpreadPicker.tsx
    DatePicker.tsx
    TimePicker.tsx
    ChatOverlay.tsx
    PatternCard.tsx
    SeedKeyCard.tsx
    DyrneResponse.tsx
  utils/
    draw.ts          (existing, patched for web CSPRNG)
    storage.ts       (existing)
    numerology.ts    (existing)
    planetary-hours.ts (existing)
    rune-casting.ts  (existing, patched for web CSPRNG)
    iching.ts        (existing, patched for web CSPRNG)
    gematria.ts      (existing)
    seed-key.ts      (existing)
    spread-engine.ts (existing)
    dyrne-chat.ts    (NEW — contextual response engine)
  data/
    cards.ts         (existing)
    futhorc.ts       (existing)
    correspondence-web.ts (existing)
  navigation/
    AppNavigator.tsx (NEW — bottom tab navigator)
```

---

## Core Innovations Already Built (from existing prototype)

These exist in the current codebase and are preserved:

**Deterministic card assignment.** Current Card and Becoming Card derived from natal profile — not random. Same profile always produces the same card.

**CSPRNG draws.** All random card draws use expo-crypto (native) or Web Crypto API (web fallback). Not Math.random().

**Seed key as portable identity.** Base64-encoded complete correspondence profile. User carries their own data.

**Three-layer reading methodology.** Surface symbol, correspondence chain, natal key synthesis.

**The seed key payload:** name, birth data, sun/moon/rising signs, planetary positions, numerology (life path, expression, soul urge, personality, maturity, personal year/month/day), karmic debts, master numbers, Chinese zodiac, MBTI, Current Card, Becoming Card, shadow profile, power level, decay tier.

---

## Phase 2 Features (deferred, listed for context)

- Card art / illustrations
- LLM-powered chat (replace rule-based engine)
- Push notifications (planetary hours, void-of-course moon, transit alerts)
- Share/steal system (single reading as shareable link)
- Seed key decay system
- Sabbat/esbat integration
- Broom closet / disguise mode
- PGP encryption features
- Steganography encode/decode
- Outcome rating system (1-5 stars per reading)

## Phase 3 Features (deferred)

- Spell builder (visual circuit-based working design)
- Servitor builder (quiz-based entity creator)
- Living grimoire (auto-populated from practice)
- Natal chart visualization (tappable, progressive disclosure)
- Correspondence oracle with conflict detection
- Spread designer canvas (Excalidraw-style)
- Materia medica / ingredient cabinet

## Phase 4 Features (deferred)

- Spread marketplace (user-generated, forkable, Dyrne-certified)
- Thoughtform / Court entities (conversational AI entities)
- Periodic synthesis reading (quarterly cross-system analysis)
- Spread events (community-wide simultaneous readings)

## Phase 5 (deferred, separate from app build)

- ARG / Alternate Reality Game (TikTok/Instagram distributed)
- Hidden Discord community
- 72-key cipher system across four paths

---

*Phase 1 spec v1.0 — 2026-05-31*
*Full product spec: dyrne_cipher_product_features.md (unchanged)*
*Primary source readings: _agent/workings/derivation-journey/[author]-reading.md*
*Magick/occult readings: _agent/workings/derivation-journey/eng_*.md*
