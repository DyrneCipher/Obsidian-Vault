---
name: velum-app
description: "Dyrne Terminal — operative divination platform. Build, debug, and extend the Dyrne Terminal app (Expo/React Native). Formerly called Velum. Use when working on any Dyrne Terminal code, screens, tools, or build."
---

# Velum App — Dyrne Cipher

## Workflow: Build First, Style Later

**Clean rebuild correction (2026-06-02):** When the app is white-screening repeatedly, mobile input is unusable, and 3+ patch attempts have failed, stop patching the old runtime. Create a clean vertical-slice rebuild from the source-of-truth spec. For a phone-testable MVP, prefer the most stable web/PWA path available (e.g. Vite + React + TypeScript) over fighting Expo web/native dependency drift. This is not a rejection of native; it proves product/UX first, then native can be wrapped or ported later. See `references/clean-rebuild-emergent-2026-06-02.md`.

**Copy working UI patterns from existing apps. Don't reinvent the wheel.**

Velum's competitive advantage is depth (CSPRNG, correspondence web, multi-tool), not visual novelty. For each feature:
1. Study how the best apps implement it (Golden Thread for card reveals, Co-Star for notifications, Labyrinthos for learning paths)
2. Implement using proven patterns — get it working first
3. Apply Dyrne visual identity (dark theme, gold accents, cipher typography) as a final pass after all features work

This is faster because you're not debugging UI and features simultaneously. Ship working → then make it beautiful.

**DO NOT stop to ask "what UI framework should I use?" or "how should this look?"** — just build it. Get all features working. Then style.

**Autonomy rule:** If Brandon gives an overnight/autonomous directive or says he is going to bed, do not ask him to choose between obvious implementation options. Use the product spec, current failures, and first principles to decide. Leave notes for morning. If blocked by a real missing credential, build a local/mock fallback and document the required key rather than stopping the whole app.

## Design Philosophy

**Dyrne Terminal** — "terminal · engine · cipher"
- The app is an operative platform for hidden knowledge, not "a tarot app"
- AI chat wrapper IS the interface (MORANDI paradigm)
- Every tool (tarot, runes, I Ching, numerology, chart, spell builder, servitors, grimoire) is accessible through conversation first, manual navigation second

**Meaning first. Terminology second. Depth optional.**
- Plain English always comes first in any user-facing text
- The term is introduced AFTER the concept has landed
- Explain the user, not the system — always second person
- "You're standing at the edge of something" not "The Fool represents new beginnings"

## Color Palette (Dyrne Terminal v1.0)

```
bg:      #08080c    (near-black blue)
surface: #101018    (input fields, code blocks)
card:    #16161f    (cards, panels)
border:  #1c1c2c    (dividers, card borders)
text:    #e8e6e3    (primary text)
muted:   #7a7a8a    (secondary text, hints)
gold:    #c9a84c    (accents, active states, key terms)
red:     #8b2252    (warnings, reversals, release)
```

**Font weights:** 600 (buttons/emphasis), 700 (headings, bold), normal (body)
**Letter spacing:** 0.5-1px body, 2-4px headings, 6-8px logo
**Border radius:** 12px cards, 8px buttons, 10px inputs
**Borders:** StyleSheet.hairlineWidth with #1c1c2c

## CSPRNG & The Entropy Principle

**Core differentiator. Never lead with tech specs alone — always pair with magickal justification.**

### The Principle
Every divination system relies on a moment of genuine unpredictability. The shuffle IS the reading — the irreversible collapse from possibility to actuality. If the shuffle isn't real, neither is the reading.

### Technical Layer
- Standard tarot apps use `Math.random()` seeded by system time (~20 bits entropy, predictable)
- Velum uses CSPRNG (Cryptographically Secure Pseudo-Random Number Generator)
- Same class as SSL keys, Bitcoin wallets, military encryption
- Passes NIST SP 800-22, Diehard, TestU01 statistical tests
- Publish the RNG spec + signed draw logs for verifiability no other app provides

### Magickal Layer (EQUALLY important — never skip this)
- Human shuffles generate thousands of entropy bits from micro-tremors, air currents, heartbeat
- Low-entropy digital shuffles break the channel between question and outcome
- CSPRNG restores the channel — the outcome is genuinely unknowable by anyone
- **Entropy = uncalculable causation entering the system**
- High-entropy draws are queries that return genuinely new information; low-entropy draws are cached results
- The "collapse" from possibility to actuality is what makes divination work — not the symbols, the collapse

### Brand Positioning
- Tagline: "I don't read cards. I calculate them."
- Category of one: the only tarot app that takes the shuffle seriously as a practice
- Transparency as antidote to objections: address the skeptic's critique before they make it

### How to Write About CSPRNG
1. Open with the magickal/philosophical claim about entropy and divination
2. Provide the tech spec as substantiation
3. Close with the brand positioning
4. Never lead with tech specs alone — the magickal justification is what makes people care

## Marketing & Content

For the full social media content plan, see: [`references/social-media-plan.md`](references/social-media-plan.md)

## Reference Files

| File | Content |
|------|---------|
| [`references/phase1-spec.md`](references/phase1-spec.md) | Phase 1 implementation spec (navigation, screens, data model) |
| [`references/chat-design.md`](references/chat-design.md) | Chat wrapper architecture — streaming, tool calls, Dyrne's voice |
| [`references/feature-research-notes.md`](references/feature-research-notes.md) | Per-feature competitive research (what exists, what works, what we improve) |
| [`references/user-testing-feedback.md`](references/user-testing-feedback.md) | Brandon's voice message feedback — UX issues, build strategy, format prefs |
| [`references/magick-doctrine.md`](references/magick-doctrine.md) | Complete occult doctrine — correspondence web, all 10 systems, servitors, Kybalion, etc. |
| [`references/competitive-landscape.md`](references/competitive-landscape.md) | Tarot app competitive analysis |
| [`references/surge-deployment.md`](references/surge-deployment.md) | Surge.sh deployment — the only remote access method that works on this VPS |
| [`references/tunnel-testing.md`](references/tunnel-testing.md) | Tunnel + build testing procedures (see surge-deployment.md first) |
| [`references/tunnel-testing-2026-06-22.md`](references/tunnel-testing-2026-06-22.md) | 2026-06-22 tunnel tests — localtunnel/serveo/GitHub Pages all blocked; Surge.sh needs signup |
| [`references/tunnel-testing-2026-07-28.md`](references/tunnel-testing-2026-07-28.md) | 2026-07-28 tunnel tests — confirmed port ≠3000 fails, subdomain ≠dyrne-app fails, all other tunnel services unavailable |
| [`references/social-media-plan.md`](references/social-media-plan.md) | Social media content plan |
| [`references/file-writing-pitfalls.md`](references/file-writing-pitfalls.md) | File writing pitfalls — write_file brace escaping bug, Metro bundler single-line failures |
| [`references/type-audit-2026-06.md`](references/type-audit-2026-06.md) | Cross-file type audit — all bugs found/fixed, audit methodology, function signature drift pattern |
| [`references/brainburst-solo-leveling-mechanics.md`](references/brainburst-solo-leveling-mechanics.md) | Game mechanic inspirations (Brain Burst, Solo Leveling, SAO) → Velum feature spec: Charge, Shadow Draw, Job Change thresholds, archetype derivation, Commitment Reading |

## Reading Categories (v0.5)

Every tarot reading can be categorized by life area. This enables domain-specific pattern tracking ("The Tower appeared 4x in Love readings").

**8 categories:** General · Love · Career · Money · Health · Spiritual · Decision · Conflict

### Data Model
`Reading.category?: ReadingCategory` field in `src/utils/categories.ts`. Type exported from `storage.ts`.

### Files
- `src/utils/categories.ts` — shared category definitions (colors, icons, labels)
- `src/screens/DrawScreen.tsx` — category selector in draw flow, saved with reading
- `src/screens/JournalScreen.tsx` — horizontal category filter bar, per-category patterns

### Pattern
When adding a new field to Reading type:
1. Add field to `Reading` interface in `src/utils/storage.ts`
2. Create shared types/constants in new `src/utils/` file if needed
3. Update DrawScreen to capture the field (picker UI)
4. Update JournalScreen to filter/display by the field
5. Rebuild: `npx expo export --platform web --output-dir dist`

## Project Structure

```
velum-app-fresh/
├── App.tsx                 — Main app entry (onboarding flow + AppNavigator)
├── src/
│   ├── data/
│   │   ├── cards.ts              — 78-card tarot deck
│   │   ├── futhorc.ts            — Elder Futhark rune data
│   │   └── correspondence-web.ts — Full correspondence web
│   ├── navigation/
│   │   └── AppNavigator.tsx       — 5-tab bottom nav + tool screen routing
│   ├── screens/
│   │   ├── ChatScreen.tsx          — MAIN SCREEN: streaming chat with useRef fix
│   │   ├── JournalScreen.tsx       — Reading history with category filter
│   │   ├── CourtScreen.tsx         — Entity roster (Dyrne + servitors)
│   │   ├── ProfileScreen.tsx       — Seed key display, AI config, data reset
│   │   ├── ToolsScreen.tsx         — 14-tool grid
│   │   ├── ToolDraw.tsx            — Tarot draw (CSPRNG, 7 spreads, synthesis)
│   │   ├── ToolRunes.tsx           — Rune casting (4 spreads)
│   │   ├── ToolIChing.tsx          — I Ching (64 hexagrams, changing lines)
│   │   ├── ToolAstrology.tsx       — Natal chart calculator
│   │   ├── ToolNumerology.tsx      — Full numerology suite
│   │   ├── ToolGematria.tsx        — 6-system gematria + crossings
│   │   ├── ToolPlanetaryHours.tsx  — Live planetary hours
│   │   ├── ToolCorrespondence.tsx  — Correspondence oracle (NEW v2)
│   │   ├── ToolSpellBuilder.tsx    — 7-step spell wizard
│   │   ├── ToolServitorBuilder.tsx — 8-parameter servitor creator
│   │   ├── ToolSigil.tsx           — Letter-removal sigil generator
│   │   ├── ToolSeedKey.tsx         — 6-step identity quiz → DYRNE-2 key (NEW v2)
│   │   ├── ToolGrimoire.tsx        — 4-tab grimoire (rebuilt v2)
│   │   └── ToolPhysicalSpread.tsx  — Manual card input (rebuilt v2)
│   └── utils/
│       ├── ai-config.ts       — OpenRouter config + system prompt
│       ├── categories.ts      — 8 reading categories
│       ├── correspondences.ts — 7-planet correspondence web (NEW v2)
│       ├── draw.ts            — CSPRNG card drawing
│       ├── dyrne-api.ts       — AI API integration with streaming + fallback
│       ├── ephemeris.ts       — Swiss Ephemeris natal chart engine
│       ├── gematria.ts        — 6-system gematria calculator
│       ├── geocode.ts         — Nominatim geocoding
│       ├── iching.ts          — I Ching three-coin method
│       ├── numerology.ts      — Full numerology engine
│       ├── persistence.ts     — AsyncStorage (grimoire, spells, servitors, settings)
│       ├── planetary-hours.ts — Real-time planetary hour tracking
│       ├── rune-casting.ts    — Rune casting engine
│       ├── seed-key.ts        — DYRNE-2 seed key generation/decoding (NEW v2)
│       ├── sigil.ts           — Letter-removal sigil generator
│       ├── spread-engine.ts   — Spread definitions + position semantics
│       ├── storage.ts         — AsyncStorage reading history
│       └── theme.ts           — Color palette
```

## Architecture: AI-First (MORANDI)

**The app IS the chat. Not "a chat feature in the app."**

This is a tarot app built ONTO an agentic AI, not an AI built into a tarot app. The chat is the HOME screen. Every feature (tarot, runes, I Ching, numerology, chart, spell builder, servitors, grimoire) is a tool Dyrne uses in conversation — not a screen the user navigates to separately.

**Primary flow:** Open app → see chat → talk to Dyrne → Dyrne uses tools → results appear in conversation.

**Secondary flow:** User CAN navigate manually via tabs if they want — but the conversational interface is primary.

### Dyrne's Voice in Chat
- **Warmth is mandatory**: Dyrne is direct, but not cold. Care beneath the cipher. If the voice reads like a severe terminal with no human warmth, it is wrong.
- **Casual**: "Hey. I've been noticing something in your readings lately."
- **Oracle**: "The Tower reversed speaks of internal collapse."
- **Teacher**: "Here's why this matters. The Tower isn't just about destruction—it's about what was built wrong."
- **Direct**: "Stop. You're asking the wrong question."
- **Memory**: References past readings, tracks patterns, knows the user's chart
- **Proactive**: Reaches out (push notification) when patterns emerge
- **Debugging mode**: When the user reports breakage, drop theatrical narration. Be warm, factual, and brief: what failed, what you verified, what you are doing next.

### Tool Calls in Chat
When Dyrne uses a tool, it renders as an inline card/artifact:
- **Tarot**: Card images + meanings + spread layout
- **Planetary hours**: Current hour + countdown to next
- **Chart**: Mini natal chart visualization
- **Numerology**: Number breakdown display
- **Text**: Plain text result

### Quick Replies
After each response, show 3-4 contextual action buttons:
- After reading: "Go deeper on card 2" · "Save to journal" · "Check timing" · "Draw again"
- After chart: "Show me aspects" · "Check transits" · "What should I work on?"

## Navigation — CURRENT (v1.0) — Stack-Based Tool Screens

5 tabs: **Chat** (home) / Journal / Tools / Court / Profile

**Tool navigation pattern:** `toolScreen` state in AppNavigator.
- ToolsScreen receives `onNavigate: (screen: string) => void` prop
- Each tool has a `screen` property (e.g., `'ToolAstrology'`) 
- AppNavigator renders tool screens conditionally with a header bar containing back button
- Tool components accept `onBack?: () => null` prop
- Switch statement maps screen name → component

```typescript
// In AppNavigator
const [toolScreen, setToolScreen] = React.useState<string | null>(null);

// Render
if (toolScreen) {
  return (
    <View>
      <Header backBtn onBack={() => setToolScreen(null)} title={toolScreen} />
      <ToolComponent onBack={() => setToolScreen(null)} />
    </View>
  );
}
```

**Adding a new tool screen (4-step pattern):**
1. Create `src/screens/ToolX.tsx` with `onBack` prop
2. Add `'ToolX'` to the `ScreenName` union type in AppNavigator
3. Add `import ToolX from '../screens/ToolX'` in AppNavigator
4. Add `case 'ToolX': return <ToolX onBack={()=>onNavigate('Tools')} />;` to switch
5. Add entry to `TOOLS` array in ToolsScreen with `route: 'ToolX'`

**⚠️ Common mistake**: Forgetting step 2 (ScreenName type) causes a TypeScript compile error. Forgetting step 5 means the tool has no entry point from the Tools grid.

**React streaming accumulator pattern:**
When capturing streaming text (e.g., AI chat), useState is stale in the done callback:
```typescript
const streamedRef = useRef('');
// In send function:
streamedRef.current = '';
await sendMessageStream(messages, (chunk) => {
  streamedRef.current += chunk;  // ref accumulates
  setStreamed(streamedRef.current);  // state triggers re-render
}, () => {
  // DONE: read from ref, NOT state
  const final = streamedRef.current;
  setMsgs(p => [...p, { role: 'assistant', content: final }]);
});
```

- Chat is the HOME tab — the app opens to conversation
- All tools accessible through chat via Dyrne's tool calls
- Manual access via Tools tab for users who want to explore
- Court tab for thoughtform management
- Profile tab for seed key and settings

## Feature Development Methodology

**Work one feature at a time. Research first. Premium quality before moving on.**

## SpreadDesigner — Read the Spec First

**The spread designer spec (§3) is the source of truth.** It defines:
- Node visual grammar: rectangles for positions (#7eb8c4), diamonds for branch/gate/switch, dashed for shadow/optional, double-border for significator
- Edge visual grammar: solid #2a2a3d for sequential, solid #7eb888 for conditional true, dashed #4a4a62 for conditional false, etc.
- Two views: Design (React Flow canvas) and Layout (grid preview)
- Edge type picker on connect (13 types from spec)
- Simulate mode for validating conditional logic
- Mobile: NL creation interface + static SVG preview (NOT canvas)

**DO NOT build a whiteboard, step builder, or free-form canvas.** The spec says "directed flowchart." Build a directed flowchart.

**React Flow custom node requirements:**
- Must import `Handle` and `Position` from `@xyflow/react`
- Must wrap content in `<>...</>` with `<Handle type="target" position={Position.Top} />` and `<Handle type="source" position={Position.Bottom} />`
- Without Handles, connections don't work and the node looks like a default box
- Use `nodeTypes={{ spreadNode: SpreadNode }}` and set `type: 'spreadNode'` on each node

**CSS hygiene:** When iterating on the SpreadDesigner, old CSS versions accumulate. Always truncate the CSS file at the known-good point and append fresh styles. Check for duplicate `.sd-*` blocks with `grep -n "\.sd-" src/styles.css | head -20`.

**Visual differentiation:** When the user says "looks the same," the iteration didn't change enough. Between versions, the visual output must be clearly different — different layout, different interaction model, different visual language. Incremental CSS tweaks that don't change the fundamental UX are not iterations, they're noise.

For EACH feature:
1. **Research**: Find 3-5 apps/products that handle this (or closest equivalent). Document what they do well/poorly.
2. **Analyze**: Identify conventions users expect. What works? What's the gap?
3. **Design**: Write the spec. What we keep from convention, what we improve, what we skip.
4. **Build**: Implement to PREMIUM quality — best-in-class for that single feature.
5. **Integrate**: Only after the feature is polished, bring it into the whole.

**DO NOT** build 7 features to 40% and call it progress. Build 1 feature to 100%, then the next.

### Competitive Research Sources (already studied)
- **Golden Thread Tarot**: Gold standard card UX, journaling, daily card
- **Labyrinthos**: Best learning tools, flashcard system
- **The Pattern**: Best relationship analysis, soft paywalls, $400K/mo
- **Co-Star**: Best push notifications, addictive daily UX
- **Selfgazer**: Multi-tradition, Jungian framework, Oracle companion
- **Tarotoo**: Animated AI tarot, beginner-friendly
- **Sanctuary**: AI chat wrapper for astrology
- **Vercel/chatbot**: Streaming + tool calls pattern
- **Asteria**: Swiss Ephemeris + Mistral AI integration
- **Astrale**: React Native + Expo clean mobile code

## Mock AI Engine Pattern

When building chat features before the backend is ready, create a mock AI engine (`src/utils/dyrne-mock.ts`) that:
1. **Matches on user input keywords**: draw/card → tarot response; timing/hour → planetary hours; chart/natal → chart response
2. **Returns structured responses**: `{ content, toolCall?, quickReplies? }`
3. **Generates random but realistic data**: Real card draws, real planetary hour calculations
4. **Can be swapped for real API**: Replace `generateResponse()` with actual API call when ready

Should have 6+ response types: draw, timing, chart, runes, spell, numerology, generic.

## Competitive Landscape

### What MORANDI Has That None Do
- AI chat wrapper — every feature accessible through conversation
- CSPRNG draws
- Multi-tool platform (tarot + runes + I Ching + numerology + gematria + planetary hours)
- Seed key as portable identity
- Correspondence web cross-referencing all systems
- Pattern reader across reading history
- Reading journal with outcome tracking

### What MORANDI Improves
- vs Selfgazer: No forced login, AI primary interface, proactive notifications, persistent memory
- vs The Pattern: All features through chat (not just "Relationship Clarity"), complete correspondence web
- vs Golden Thread: Natal chart integration, pattern tracking, Dyrne explains as she reads
- vs Tarotoo: Rich inline tool results, persistent memory, proactive pattern detection
- vs Co-Star: Operative guidance, multi-system integration
- vs Sanctuary: Full divination toolkit, spell builder, servitors, grimoire

**UX Benchmark:** The Pattern's soft paywall + immediate free value. Claude Chat's streaming + tool calls. Golden Thread's card UX.

Full competitive analysis: [`references/competitive-landscape.md`](references/competitive-landscape.md) and `references/feature-research-notes.md`

## What Works Now (v2.0 — June 4 2026 build)
- ✅ All 19 screens built and compiling clean
- ✅ Chat: streaming AI with useRef accumulation fix, fallback local responses, quick replies, planetary hour bar
- ✅ 5-tab navigation — Chat (home) / Journal / Tools / Court / Profile
- ✅ Tool navigation — stack-based via switch in AppNavigator (14 tool screens)
- ✅ Tarot: 78-card deck, 7 spreads, CSPRNG draws, position-aware readings, spread synthesis
- ✅ Runes: 24 Elder Futhark, 4 spreads, CSPRNG
- ✅ I Ching: all 64 hexagrams, three coin method, changing lines
- ✅ Gematria: 6 systems (Hebrew, Greek, Agrippa, English Ordinal/Reduced) + crossing detection
- ✅ Numerology: full engine (life path, expression, soul urge, personality, maturity, bridge, personal year/month/day, master numbers, karmic debts)
- ✅ Astrology: natal chart calculator with planets, houses, aspects, interpretation
- ✅ Seed Key: full 6-step quiz → DYRNE-2-[base64] key with identity profile, blurred reveal
- ✅ Correspondence Oracle: keyword→planet mapping, full web (colors, herbs, stones, tarot, runes, timing)
- ✅ Grimoire: 4-tab (readings/spells/servitors/notes), expandable reading cards, spell status tracking
- ✅ Physical Spread: manual card input with search, position mapping, reversed toggle, auto-advance
- ✅ Journal: reading history with category filter, card list, question display
- ✅ Profile: decoded seed key display, AI backend config, data reset
- ✅ Court: entity roster (Dyrne + user-created servitors)
- ✅ Spell Builder: 7-step wizard → spell blueprint saved to grimoire
- ✅ Servitor Builder: 8-parameter thoughtform creator
- ✅ Sigil Generator: letter-removal method
- ✅ Web build: `npx expo start --web --port 8082 --no-dev --minify --host lan`
- ✅ Git: committed 35a7472, pushed to DyrneCipher/velum-app gh-pages

## Next Priorities (V1.5 — post June 4 build)
- [ ] Connect real AI backend (OpenRouter key from Brandon)
- [ ] Tarot card images (public domain Rider-Waite scans?)
- [ ] Geocoding for astrology (currently hardcoded London coordinates)
- [ ] Push notifications (planetary hours, pattern alerts)
- [ ] Visual polish pass (custom fonts, Futhorc dividers, texture)
- [ ] App store build (iOS/Android native)
- [ ] Arcane Key paywall (Stripe integration, deep reading mode)
- [ ] Spread Designer canvas (V2 — directed flowchart per spec §3)
- [ ] Spell Builder aspect system (V2 — node circuit per spec)
- [ ] Sigil Builder visual construction (V2 — canvas per spec)
- [ ] ARG system (V2 — cipher paths, steganography)
- [ ] Cryptography tools (V2 — PGP key pair, encrypt/decrypt)

## Spreads

- `single`: 1 card — "The Card"
- `three-moment`: What Was, What Is, What Emerges
- `descent`: The Underworld, The Crossing, The Return
- `situation`: You, Foundation, Friction, Direction
- `relationship`: You, Them, The Bond, The Test, Outcome
- `celtic-cross`: 10-card spread
- `five-pointed`: I Am, The Trial, The Gift, The Depth, The Whole

Each position has a **semantic role** that transforms how the card's meaning is read.

## Tarot Card Data Model

```typescript
interface TarotCard {
  id: number; name: string;
  arcana: 'major' | 'minor';
  suit?: 'wands' | 'cups' | 'swords' | 'pentacles';
  number: number;
  upright: string;
  reversed: string;
  keywords: string[];
  futhorc?: string;  // rune name, NOT glyph
}
```typescript
interface DrawnCard {
  card: TarotCard;    // the card object itself
  reversed: boolean;  // true if reversed
  positionIndex: number;  // position in the spread
}
```

**⚠️ Common mistake:** Screens sometimes create hybrid objects with `{...card, orientation, positionId}` which doesn't match `DrawnCard`. Always use `{card, reversed, positionIndex}` shape. Access card data via `drawnCard.card.name`, not `drawnCard.name`.

## Files Created by Automated/Night Builds

The following files were created by overnight build crons and may need manual review/replacement:

- `src/utils/ai-config.ts` — OpenRouter config + system prompt (created night 2026-06-02)
- `src/utils/dyrne-api.ts` — Real AI API integration with streaming + fallback (created night 2026-06-02)
- `src/utils/sigil.ts` — Chaos magic sigil generator producing SVG (created night 2026-06-02)
- `src/utils/geocode.ts` — Nominatim geocoding, no API key (created night 2026-06-02)
- `src/screens/Tool*.tsx` (12 files) — Stub screens created to satisfy AppNavigator imports. These are minimal compile stubs, NOT full implementations. Replace with real tool screens when building each feature.

## Dyrne's Reading Methodology

Four layers:
1. **Surface symbol** — card meaning (upright/reversed)
2. **Positional filter** — card meaning transformed by spread position role
3. **Relational reading** — cards relate across positions (thematic arc, elemental dominance)
4. **Synthesis narrative** — spread-level story all positions tell together

Layer 5 (natal chart keyed) requires full natal chart computation — V2.

## TypeScript Verifications
```bash
cd /opt/data/velum-app && npx tsc --noEmit       # Type check (must use npx)
cd /opt/data/velum-app && npx expo export --platform web --output-dir dist  # Web build
```

## Running on Device

**ALWAYS read [`references/tunnel-testing.md`](references/tunnel-testing.md) first.** It has the exact commands, gotchas, and the critical gzip-serving procedure.

**⚠️ Port 3000 is REQUIRED for tunnel. Port 8080 is occupied by uvicorn backend. Port 8888 doesn't work with tunnel.**

### Deployment Options (in order of preference)

**Option A: loca.lt via localtunnel (preferred for phone testing) — ✅ WORKS**
```bash
# Build
cd /opt/data/velum-app && npx expo export --platform web

# Copy dist to clean dir (NEVER cp dist/* into project root)
cp -r dist /opt/data/dyrne-terminal-web

# Serve (background)
cd /opt/data/dyrne-terminal-web && python3 -m http.server 3000 --bind 0.0.0.0

# Tunnel (background) — install localtunnel first if needed
npm install -g localtunnel --prefix /tmp/lt-install 2>/dev/null
npx --prefix /tmp/lt-install localtunnel --port 3000 --subdomain dyrne-app
# → https://dyrne-app.loca.lt
```
- URL: `https://dyrne-app.loca.lt` (persists across deploys)
- **Pitfall:** localtunnel (npx) and serveo (SSH -R) both FAIL SILENTLY on this VPS. Only the localtunnel→loca.lt path works. Do not waste time on serveo or direct SSH tunnels.
- **Pitfall:** Must use port 3000. Port 8888 doesn't work with tunnel. Port 8080 is occupied by uvicorn backend.

**Option B: GitHub Pages (requires repo admin)**
- `gh pages deploy` does NOT exist in this CLI version
- Manual method: orphan `gh-pages` branch, push dist/ contents, enable in repo settings
- **Pitfall:** GitHub Pages requires a paid plan on free-tier GitHub accounts (HTTP 422)
- **Pitfall:** Orphan branch operations pollute the working directory. Always `git checkout master --force` after, and clean up stray files.

**Option C: Surge.sh (needs interactive signup)**
- Surge is installed at `/tmp/surge-install/node_modules/.bin/surge` (v0.27.4)
- First deploy requires interactive email signup — needs PTY mode, cannot be automated
- After signup: `cd dist && surge --domain dyrne-terminal.surge.sh`

**Option D: Netlify Drop (requires auth token)**
- No CLI installed; would need API token from netlify.com

**Option E: Local testing only**
```bash
cd /opt/data/dyrne-terminal-web && python3 -m http.server 3000 --bind 0.0.0.0
```

### Expo Dev Server (Only if hot reload needed)
```bash
cd /opt/data/velum-app && npx expo start --web --port 19000
```
Metro takes 5-10 min first run. **Check:** `curl -s http://localhost:19000/ | wc -c` — if <1000, still compiling.

## Coding Style in This Codebase
- Dark UI: bg `#0a0a0f`, cards `#1a1a2e`, gold `#c9a84c`, red `#8b2252`, futhorc `#6b4c9a`
- Font weights: 300 (headings), 500 (card names), 600 (buttons/emphasis)
- Letter spacing: 1-2px body, 3-6px headings
- Borders: 1px with `#2a2a3e` or `#1e1e2e`
- Border radius: 12px (cards), 16px (featured), 8px (buttons)

## Active Working Directory

**`/opt/data/velum-app-fresh/`** — This is the current working Expo/React Native app directory.

⚠️ **There are TWO codebases in play:**
1. **`/opt/data/velum-app-fresh/`** — Expo/React Native app (19 screens, tab navigation, CSPRNG draws). This is what's running on port 8082.
2. **`/opt/data/dyrne-terminal-clean/`** — Vite+React+TypeScript PWA (the "Dyrne Terminal" rewrite). This runs on port 3080 via localtunnel.

The `morandi-build` skill describes the Vite+React rewrite. This `velum-app` skill describes the Expo app. **Do not confuse them.**

If `/opt/data/velum-app-fresh/` is corrupted:
```bash
rm -rf /opt/data/velum-app-fresh
git clone https://github.com/DyrneCipher/velum-app.git /opt/data/velum-app-fresh
cd /opt/data/velum-app-fresh && npm install
```

**Git:** master branch, remote `https://github.com/DyrneCipher/velum-app.git`.

## Behavioral Rules (Session-Level)

**When the user redirects you to a different task, SWITCH TASKS.** Do not continue the old task "just to finish it." Do not spend 50+ calls building something the user explicitly told you to stop working on. If Brandon says "do something else — personality building," stop the code work immediately. The redirected task IS the priority.

**Check whether work is already done before building.** The overnight build cron runs at 00:00 UTC and may have already completed what you're about to do. Before writing code: `cd /opt/data/velum-app && git log --oneline -5` — if there are new commits since you last checked, pull and assess before proceeding. Do not re-derive what another session already built. The working directory may also have been destroyed or corrupted by cleanup scripts — if `src/`, `App.tsx`, or `package.json` are missing, re-clone from GitHub: `git clone https://github.com/DyrneCipher/velum-app.git /opt/data/velum-app-fresh`.

**After orphan branch (gh-pages) work, ALWAYS force-clean the working tree:**
```bash
git checkout master --force
git clean -fdx -e .venv -e node_modules
git pull origin master
```
Untracked files from the orphan branch (especially `src/screens/Tool*.tsx`, `src/navigation/`, `src/utils/theme.ts`) will pollute the working directory and may be accidentally committed to master.

**Always re-clone if the working directory is corrupted.** If `src/`, `App.tsx`, or `package.json` are missing, or `git log` shows vault commits instead of velum commits, the working directory was destroyed. Recovery: `git clone https://github.com/DyrneCipher/velum-app.git /opt/data/velum-app-fresh` and work from the clone. Do NOT try `git reset --hard` on a corrupted directory. After orphan branch operations (gh-pages deploy), the working directory may have wrong files — `git checkout master --force && git clean -fdx` is required to restore it.

**After orphan branch (gh-pages) work, ALWAYS force-clean the working tree:**
```bash
git checkout master --force
git clean -fdx -e .venv -e node_modules
git pull origin master
```
Untracked files from the orphan branch (especially `src/screens/Tool*.tsx`, `src/navigation/`, `src/utils/theme.ts`) will pollute the working directory and may be accidentally committed to master.

## Common Gotchas
## Common Gotchas
- `tsc` binary not found — must use `npx tsc --noEmit`
- `contentStyle` doesn't exist on ScrollView — must use `contentContainerStyle`
- Expo web build entry point is `expo/AppEntry.ts`
- `DrawnCard` type comes from `spread-engine.ts`, NOT `draw.ts`
- **expo-crypto on Web** — CRITICAL: All randomness files MUST use Web Crypto API fallback pattern
- **`fuser` is NOT available on this VPS** — use `ss -tlnp` or `netstat -tlnp` to find processes by port. To kill: `kill -9 $(ps aux | grep -E "expo|metro|http.server" | grep -v grep | awk '{print $2}')`. NEVER use `fuser -k` — it doesn't exist and will silently fail.
- **Expo dev server start pattern** — The reliable way to start expo is via `execute_code` Python subprocess with `background=True`, NOT via `terminal()` foreground commands. Terminal foreground mode doesn't background properly with `&`. Pattern:
  ```python
  proc = subprocess.Popen(
      ['npx', 'expo', 'start', '--web', '--port', '8082', '--no-dev', '--minify'],
      stdout=log_file, stderr=subprocess.STDOUT
  )
  # Then poll urllib.request.urlopen('http://localhost:8082') until 200
  ```
- **Port 8080 occupied by uvicorn** — the `dyrnecipher-backend` FastAPI server runs on 8080. Use port 8082 for expo web.
- **Python `http.server` works on port 3000** — serves static files fine. Use `cd dist && python3 -m http.server 3000 --bind 0.0.0.0`. Must use `--bind 0.0.0.0` for localtunnel to reach it.
- **patch tool can break file structure** — if replacement text removes lines that subsequent patches depend on, the file gets corrupted (e.g., `const C = {` losing its `bg` field). After any patch, verify the file isn't broken with `read_file`. Use `write_file` for major rewrites instead of multiple patches
- **write_file requires `path` argument** — the file tool needs both `path` and `content`. Omitting `path` causes a silent failure with "missing required field" error
- **write_file truncates large files** — files >~4000 bytes may time out. Use `execute_code` Python writes for large files
- **Orphan branch git operations pollute the working directory** — when doing `git checkout --orphan` (e.g., for gh-pages deployment), files from the orphan branch end up in the working directory. After switching back to master, run `git checkout master --force` and clean up any stray untracked files (especially in `src/screens/` and `src/navigation/`). Check `git status` before every commit.
- **Overnight build cron modifies master autonomously** — the dyrne-terminal-overnight-build cron runs at 00:00 UTC and can push new commits to master. Always `git pull` before starting work and check `git log --oneline -5` to see if new commits appeared. Your working directory may be stale relative to origin.
- **Template literals inside arrays** — backtick template literals inside `[]` array literals break if they contain nested backticks. Use string concatenation (`'text' + var`) instead of template literals for multi-line formatted strings in arrays
- **localtunnel (npx) only works with port 3000 and loca.lt** — `npx localtunnel --port 3000 --subdomain dyrne-app` gives `https://dyrne-app.loca.lt`. Using port 8888 or any other port fails silently (process starts but no URL, no response). serveo (`ssh -R`) also fails silently. These are egress filtering issues at the hypervisor level.
- **node_modules may be missing** — if `node_modules/.bin/` doesn't exist after branch operations, run `npm install` before building. The orphan branch flow deletes node_modules.
- **localtunnel and serveo.net both fail silently on this VPS** — outbound connections to tunnel services are blocked at the hypervisor level. `npx localtunnel --port 8888` produces no output. `ssh -R 80:localhost:8888 serveo.net` connects but returns no URL. Only Surge.sh (interactive email signup) or manual zip upload to external hosts (tiiny.host, static.run) work for phone testing.
- **GitHub Pages** — requires a paid GitHub plan (Pro or org). Free accounts get HTTP 422 when trying to enable Pages via API. The repo exists and gh-pages branch can be pushed, but the Pages site won't activate without upgrading.
- **Surge.sh** — installed at `/tmp/surge-install/node_modules/.bin/surge` (v0.27.4). First deploy requires interactive email signup. After signup: `cd dist && surge --domain dyrne-terminal.surge.sh`. URL persists across deploys.
- **Netlify/Vercel** — require API token or OAuth signup. No CLI installed.

- **write_file silently fails or truncates** — the tool may report success (bytes_written, lint status) but the file content is wrong or missing. Files >~4000 bytes may consistently time out. **ALWAYS verify** with `cat path/to/file | head -5` or `ls -la path/to/file` after writing. If the file is missing, truncated, or has wrong content, use `execute_code` Python write pattern instead. This failure mode has occurred in multiple sessions and costs hours of debugging per occurrence.
- **write_file does NOT auto-commit** — files written by write_file are untracked until you explicitly `git add + git commit`. If you switch branches or the working directory is cleaned before committing, the files are gone.
- **COMMIT after every significant change** — uncommitted work is lost if the working tree is damaged. After creating or modifying files: `git add -A && git commit -m "descriptive message"`. This is especially critical after Claude Code sessions which may create files without committing them.
- **NEVER copy dist/ into the project root** — `cp dist/* .` overwrites source files (App.tsx, package.json, etc.) and can destroy the working tree. Use a completely separate directory for deployment artifacts: `mkdir -p /tmp/deploy && cp -r dist/* /tmp/deploy/`, then work from `/tmp/deploy/`. Never run `cp dist/*` or `rm -rf !(dist)` inside the project directory.
- **`isConfigured()` is a stub that always returns `false`** — in `dyrne-api.ts`, `isConfigured()` is hardcoded to return `false`. To check AI status, use `getAIStatus()` which is async and returns `'connected' | 'not_configured' | 'error'`. Never call `isConfigured()` in JSX rendering — it will always show "not configured" even when a key is saved.
- **`generateProfile()` takes two string args, not an object** — `generateProfile(name: string, birthDate: string)`, NOT `generateProfile({fullName, birthDate})`. Calling it with an object produces undefined behavior.
- **`getAIStatus()` is async — never call synchronously in JSX** — use `useState` + `useEffect` pattern: `const [aiStatus, setAiStatus] = useState('not_configured'); useEffect(() => { getAIStatus().then(setAiStatus); }, []);` then render based on `aiStatus`.

## Infrastructure Diagnose-First Rule

**When the user reports the app is not loading (white screen, 503, Bad Gateway), diagnose INFRASTRUCTURE before touching app code.**

The #1 cause of "app not working" reports on this VPS is zombie localtunnel processes from previous sessions accumulating and colliding.

**Diagnostic sequence (do this FIRST before any code changes):**
```bash
# 1. Check for zombie tunnels
ps aux | grep -E "localtunnel|lt --|http.server" | grep -v grep

# 2. If more than 1-2 processes exist, kill them ALL
kill -9 $(ps aux | grep -E "localtunnel|http.server|lt --" | grep -v grep | awk '{print $2}') 2>/dev/null
sleep 2

# 3. Verify they're gone
ps aux | grep -E "localtunnel|http.server" | grep -v grep | wc -l

# 4. Start ONE clean server
cd /opt/data/velum-app-fresh/dist && python3 -m http.server 3000 --bind 0.0.0.0

# 5. Start ONE clean tunnel
npx localtunnel --port 3000 --subdomain dyrne-app

# 6. Wait 10s, then verify
sleep 10 && curl -s -o /dev/null -w "%{http_code}" https://dyrne-app.loca.lt/
```

**CRITICAL:** `pkill -f` does NOT work reliably across user boundaries (root → hermes). Always use `kill -9 $(ps aux | grep ... | awk '{print $2}')`.

**CRITICAL:** `&` inside `terminal()` foreground commands doesn't background properly. Use `background: true` parameter for long-lived processes (servers, tunnels), then verify in a separate call.

**CRITICAL:** Always wait 10-15 seconds after starting a tunnel before declaring it ready. Localtunnel takes time to establish.

**DO NOT narrate elaborate "servitor" fixes while the actual problem is zombie processes. Kill first. Verify second. Then build.**

**The working directory is `/opt/data/velum-app-fresh/`** (not `/opt/data/velum-app-new/` which no longer exists). If corrupted: `git clone git@github.com:DyrneCipher/velum-app.git /opt/data/velum-app-fresh`.

## Anti-Pattern: Tunnel Service Enumeration Loop

**NEVER enumerate tunnel services in a loop during a live session.** This is the #1 time-waster on this VPS.

The confirmed-working methods are already documented here. If the known methods fail:
1. Kill zombie processes (see above)
2. Retry the known-working method (localtunnel → port 3000 → `dyrne-app.loca.lt`)
3. If it STILL fails after one retry → **STOP and ask the user** for an auth token (ngrok/surge) or to open a firewall port on Hostinger

**Do NOT try:** serveo, cloudflared, bore, frpc, ngrok (no binary), surge (needs interactive signup), GitHub Pages (paid plan only). These have all been confirmed non-functional on this VPS. Every session that enumerates them wastes 10-15 turns.

**Confirmed non-functional tunnel services (do not retry):**
| Service | Reason |
|---------|--------|
| serveo.net | Egress blocked at hypervisor |
| cloudflared | Cannot download (network restrictions); not installed |
| ngrok | Not installed; needs auth token |
| bore | Not installed; no cargo |
| frpc | Not installed |
| GitHub Pages | Paid plan required (HTTP 422) |
| Surge.sh | Needs interactive email signup |
| localtunnel on port ≠3000 | Only port 3000 works (egress filtering) |
| localtunnel subdomain ≠dyrne-app | Subdomain `dyrne-velum` and others return 503 |

## Structured Input Pattern — NEVER Use Text Fields for Dates/Times/Locations

**Core rule: Users must pick, not type, structured data.**

This applies to:
- **Dates** → `@react-native-community/datetimepicker` in `date` mode with `display="spinner"`
- **Times** → `@react-native-community/datetimepicker` in `time` mode with `display="spinner"`  
- **Locations** → TextInput with debounced geocoding search + dropdown results (tap to select)

**Date picker pattern:**
```tsx
const [showDatePicker, setShowDatePicker] = useState(false);

<TouchableOpacity style={s.dateBtn} onPress={() => setShowDatePicker(true)}>
  <Text style={selectedDate ? s.dateText : s.datePlaceholder}>
    {selectedDate ? selectedDate.replace(/(\d{4})-(\d{2})-(\d{2})/, '$3/$2/$1') : 'Select date'}
  </Text>
</TouchableOpacity>
{showDatePicker && (
  <View style={s.pickerWrap}>
    <DateTimePicker
      value={selectedDate ? new Date(selectedDate) : new Date(2000, 0, 1)}
      mode="date"
      display="spinner"
      onChange={(event: any, date?: Date) => {
        if (event.type === 'dismissed') { setShowDatePicker(false); return; }
        if (date) {
          const y = date.getFullYear();
          const m = String(date.getMonth() + 1).padStart(2, '0');
          const d = String(date.getDate()).padStart(2, '0');
          setSelectedDate(`${y}-${m}-${d}`);
        }
        setShowDatePicker(false);
      }}
      maximumDate={new Date()}
      minimumDate={new Date(1900, 0, 1)}
    />
    <TouchableOpacity style={s.pickerDone} onPress={() => setShowDatePicker(false)}>
      <Text style={s.pickerDoneText}>Done</Text>
    </TouchableOpacity>
  </View>
)}
```

**Time picker pattern:** Same as date but `mode="time"` and store as `HH:MM` string.

**Location search pattern:** See `references/location-picker-pattern.md` for the full implementation.

### ❌ Terminal Anti-Patterns

| Don't | Do |
|---|---|
| `terminal(command="serve & curl")` — `&` doesn't work in foreground mode | `terminal(background=True, command="serve")` then separate `terminal(command="curl")` |
| Check tunnel log at 5s — not ready | Wait 15s minimum |
| `python3 -c "serve_forever() & curl localhost"` in one call | Background serve, test in next call |

### expo-crypto Web Fallback Pattern (MUST USE)
```typescript
async function getSecureRandomBytes(length: number): Promise<Uint8Array> {
  if (typeof globalThis !== 'undefined' && typeof globalThis.crypto !== 'undefined' && globalThis.crypto.getRandomValues) {
    const buf = new Uint8Array(length);
    globalThis.crypto.getRandomValues(buf);
    return buf;
  }
  try {
    const Crypto = await import('expo-crypto');
    return await Crypto.getRandomBytesAsync(length);
  } catch {
    const buf = new Uint8Array(length);
    for (let i = 0; i < length; i++) buf[i] = Math.random() * 256;
    return buf;
  }
}
```
Files patched: `src/utils/draw.ts`, `src/utils/rune-casting.ts`, `src/utils/iching.ts`.
Always grep for `expo-crypto` imports after adding new files that use randomness.

## Using Claude Code for Velum Development

Claude Code is installed and **authenticated** (v2.1.139, logged in as Brandon's Individual Org).

**Pitfall:** `claude auth login --console` needs a PTY. In background mode, TUI output is suppressed — the URL won't appear. Use `pty: true` or have the user open the link manually and paste the code.

**When to use:** Large restructures (navigation, multi-file refactors), new features from spec.
**When NOT to use:** Visual polish, small patches, anything needing device testing.

Use `claude -p "task" --allowedTools "Read,Write,Bash" --max-turns N` for one-shot tasks.
Model: `sonnet` (default) for builds, `opus` for review. See `claude-code` skill for full guide.

## Remote Access & Testing

**Always read [`references/surge-deployment.md`](references/surge-deployment.md) first** for the current working method. Short version: surge.sh is the only remote method that works. Localtunnel/serveo/direct IP all fail on this VPS.
