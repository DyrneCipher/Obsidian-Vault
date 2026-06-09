---
name: morandi-build
description: MORANDI — AI-first tarot platform build protocol. One feature at a time, premium quality. Research → Design → Build → Polish → Quality Gate → Move on.
---

# MORANDI Build Protocol

## THE USER'S DIRECTIVE (embed this in your workflow)

Brandon said: "Work one feature at a time. Market research on how other apps handle the feature. Look at and improve upon Selfgazer. Work on each feature individually and get it to premium quality before moving on. Research → analyze how it fits the app's current and future needs → model based on convention and what works → once all features work individually, bring them all together."

This is not a suggestion. It is the governing workflow constraint. Violation = rework.

## THESIS
This is NOT a tarot app with an AI chat feature. This is an agentic AI platform — the chat IS the interface.

## APP NAME: DYRNE TERMINAL
**The product is called Dyrne Terminal.** Not Velum. Velum = the engine/protocol underneath. Tagline: "terminal · engine · cipher". All onboarding, headers, chat messages, and UI labels say "Dyrne Terminal" or "Dyrne" (the AI entity).

**Brand architecture:** DYRNE TERMINAL (app) → VELUM (engine/protocol) → CIPHER (user's personal signature).

**Naming rationale:** "Tarot Terminal" was considered and rejected — too narrow (app has 10+ divination systems), "terminal" alone skews male/developer, negative frames (airport, terminal illness). "Dyrne Terminal" personalizes it, signals tool-for-thinking, maps to MORANDI paradigm (chat-first), and is ownable — no competitor uses it. See references/dyrne-terminal-naming.md for full research document.

## PER-FEATURE MANDATORY PROTOCOL (never skip steps)

For EACH feature, complete ALL steps in order. Do not start the next feature until the current one passes ALL 7 quality checks.

### Step 1: Research (mandatory before any code)
1. Find 3-5 apps or products that handle this feature (or closest equivalent)
2. Document what each does well and poorly
3. Identify conventions users expect
4. Write findings to `/opt/data/cache/documents/FEATURE-[name]-RESEARCH.md`
5. This research file becomes reference for the build — do not throw away

### Step 2: Design (mandatory before any code)
1. Write a design note: what we keep from competitors, what we improve, what we skip
2. Define UI layout, component hierarchy, data flow
3. Map how it connects to the chat (if it's a tool Dyrne uses) or if standalone
4. Write to `/opt/data/cache/documents/FEATURE-[name]-DESIGN.md`

### Step 3: Build & Verify
1. Implement the feature following existing color system and patterns
2. **Every session: rebuild and verify.** Run `npx expo export --platform web` before moving on.
3. Fix any syntax errors immediately — don't pile up broken files.

### Step 4: Polish
1. Animations smooth? Micro-interactions feel right?
2. Copy sharp? No filler words?
3. Edge cases handled? Empty states? Error states?

### Step 5: Quality Gate (ALL 7 must pass)
1. ✓ Feels premium (not "good enough")
2. ✓ Would you pay money for this?
3. ✓ Works without explanation
4. ✓ Animations/transitions smooth
5. ✓ Copy sharp, distinct to Dyrne's voice
6. ✓ Dyrne's voice natural and consistent
7. ✓ Would make someone switch from competitor apps

**If ANY check fails → go back to Step 4.**

## RESEARCH-FIRST ENFORCEMENT
Brandon explicitly corrected: "Let me research what actually works in this space before I build more." 
This is NOT optional. Before building ANY feature:
1. Study 3-5 competitor apps/products
2. Document what works and what doesn't in a research file
3. Extract design patterns from references (even non-tarot ones like napole0n.ai's code backdrop aesthetic)
4. Write a design note before writing ANY code
Doing research after building = rework = violation of the mandatory protocol.

## CREATIVE AUTONOMY PROTOCOL (2026-06-27)
Brandon explicitly directed: "Don't ask me questions about style directions. Take your idea, do market research, come up with 3-5 unique potential directions, use market research again to pick the best one. If you really need an answer from me, show me ALL the thinking and research so I can make a choice."

This applies to ALL creative/design decisions (visuals, animations, UX flows, naming, branding):
1. **Never ask open-ended style questions** ("what style do you want?", "how should this look?")
2. **Generate 3-5 distinct directions** with clear rationale for each
3. **Research each direction** against market/audience fit
4. **Pick the best one** with documented reasoning
5. **Only ask Brandon if truly blocked** — and when you do, show all research + all options + your recommendation
6. **Default to action** — if you can decide, decide. Don't stall for approval on creative calls.
7. **Show your work** — present the full thinking trail (research → options → evaluation → choice) so Brandon can redirect if needed

## BUILD ORDER (updated 2026-06-04 — Dual Codebase)

⚠️ **There are TWO codebases:**
1. **Expo/React Native app** at `/opt/data/velum-app-fresh/` — 19 screens, tab navigation, running on port 8082. Managed by `velum-app` skill.
2. **Vite+React+TS PWA** at `/opt/data/dyrne-terminal-clean/` — Single tarot entry point, glassmorphic panels, running on port 3080. This is the "Dyrne Terminal v2" rewrite.

**Do not confuse them.** The morandi-build skill primarily governs the Vite+React rewrite. The velum-app skill governs the Expo app. When the user says "the app" without clarification, check which one they mean by context (port 3080 = Vite, port 8082 = Expo).

**Current stack for Vite+React (primary):**
- Vite + React + TypeScript (PWA)
- Repo: `DyrneCipher/dyrne-terminal-v2` (private, master branch)
- Working directory: `/opt/data/dyrne-terminal-clean`
- Bundle target: <300KB
- Port 3080 + localtunnel → https://dyrne-terminal.loca.lt

**Phase 1 — Core (DONE):**
1-13. ✅ Toolbox grid nav, Dashboard, Chat, **Unified Tarot Menu** (single entry point → Draw/Physical/Builder/Table), CSPRNG shuffle animation with visible code backdrop (runs continuously until stopped), Spread Result (save/journal/chat), Physical Card Entry (manual placement), Spread Designer v4 (directed flowchart: Design + Layout views, custom node types per spec, edge type picker, simulate mode), Natal Chart (SVG wheel), Correspondence Oracle, Working Log (7-var pattern recognition), Materia Medica, Journal (auto-tagged with moon/astrology data), Grimoire (with spell follow-up tracking), Profile, Profiles (other people's charts with timezone support)
14. ✅ **BackgroundCanvas** — Latent Cathedral shader system (6 presets: onboarding, dashboard, tarot, reading_table, chart, grimoire). Canvas 2D, 60fps, zero deps. Crossfade transitions. See `references/background-canvas-system.md`
15. ✅ **SpreadGraph Engine** — `src/lib/spread-engine.ts` (compilePlan, executeSpread, elemental dignities, timing capture) + `src/lib/spread-presets.ts` (7 presets: Single, Three Card, Celtic Cross, Shadow, Elemental Diagnosis, Decision, Pattern Interrupt)

**Phase 2 — Remaining from spec (PENDING):**
14. ⬜ Runes — Elder Futhark + Anglo-Saxon Futhorc casting
15. ⬜ I Ching — Three coin method, 64 hexagrams
16. ⬜ Gematria — Multiple systems + crossing values
17. ⬜ Spell Builder — Visual circuit/node programming environment
18. ⬜ Servitor Builder — Quiz-based soul doc generator
19. ⬜ Spread Marketplace — User-generated spreads with fork/modify
20. ⬜ The Court — Thoughtform chat with multiple entities
21. ⬜ ARG — Dyrne Cipher Alternate Reality Game

**Phase 3 — Occult Intelligence (PENDING):**
22. ⬜ Operational Mode Detection
23. ⬜ Blush Tracker
24. ⬜ Fortuna Assessment
25. ⬜ Eternal Recurrence Filter

**Phase 4 — Ship:**
26. ⬜ Real AI Backend (needs API key from Brandon)
27. ⬜ Push Notifications
28. ⬜ App Store Prep

## VPS ENVIRONMENT (updated 2026-06-27)
- **Port 3080**: Python http.server running from `/opt/data/dyrne-terminal-clean/dist`
- **localtunnel**: Running on port 3080, subdomain `dyrne-terminal` → `https://dyrne-terminal.loca.lt`
- **Build command**: `cd /opt/data/dyrne-terminal-clean && npm run build`
- **Deploy**: Auto-served from dist directory after build
- **Git**: `git -C /opt/data/dyrne-terminal-clean` (never `cd && git`)
- **Project location**: `/opt/data/dyrne-terminal-clean`
- **Bundle**: 301KB as of 2026-06-27 (BackgroundCanvas added ~12KB)
- **DO NOT commit dist/ or node_modules/** — `.gitignore` covers both
- **Deploy pipeline**:
  ```bash
  cd /opt/data/dyrne-terminal-clean
  npm run build
  # Server (background):
  cd dist && python3 -m http.server 3080 &
  # Tunnel (background):
  npx localtunnel --port 3080 --subdomain dyrne-terminal &
  # Verify:
  curl -s -o /dev/null -w "%{http_code}" https://dyrne-terminal.loca.lt/
  ```

## DEPLOYMENT
```bash
cd /opt/data/dyrne-terminal-clean
npm run build
# Files auto-served from dist/ via python http.server on port 3080
# Tunnel: npx localtunnel --port 3080 --subdomain dyrne-terminal
```

## KEY FILES (Vite+React)
- `src/App.tsx` — Entry + all screens (toolbox, dashboard, chat, draw, spread, chart, oracle, etc.)
- `src/components/BackgroundCanvas.tsx` — Latent Cathedral shader system (6 presets, canvas 2D, 60fps)
- `src/styles.css` — Complete Operative OS theme (see `references/ui-blueprint-analysis.md` for full spec)
- `src/lib/tarot.ts` — 78-card deck, CSPRNG draw, secureShuffle (returns visible random values) — see `references/csprng-shuffle-animation.md`
- `src/lib/natal-chart.ts` — Pure TS natal chart engine (Sun through Pluto, houses, aspects)
- `src/lib/chart-meanings.ts` — Planet-in-sign meanings, plain English first
- `src/lib/daily.ts` — Planetary hours, moon phase, personal day/month/year, correspondence database
- `src/lib/grimoire.ts` — Working log entries, 7-var pattern recognition, materia medica inventory
- `src/lib/profile.ts` — Profile creation, seed key generation
- `src/lib/storage.ts` — localStorage wrapper
- `public/manifest.json` — PWA manifest
- `public/icon-192.png`, `public/icon-512.png` — PWA icons
- `references/city-database.md` — City/timezone database for natal chart accuracy
- `references/csprng-shuffle-animation.md` — CSPRNG animation pattern spec

## DESIGN PRINCIPLES
1. Meaning first. Terminology second. Depth optional.
2. Explain the user, not the system.
3. The app IS the chat. (Kernel-First: Chat is the OS Kernel).
4. Progressive disclosure.
5. Every feature through conversation.
6. **Operational OS Aesthetics**: Use "SERVICE // ACTION // STATUS" headers. Prefer boxy/square geometry (2px radius) over rounded UI. Use high-contrast "Glow Gold" against deep violet (#06020D) backgrounds.
7. **Ritual-Based UX**: Require manual "Tap-to-Flip" (Reveal Ritual) for cards. CSPRNG shuffle animation makes randomness visible.
8. **Onboarding (Handshake Protocol)**: Sequential reveal (not all fields at once). "Temporal Anchor" (DOB) via segmented selectors (NOT text fields). "Location Quarter" (Place) via searchable dropdown with city+timezone database. Birth time optional with checkbox toggle.
9. **Reasoning Engine**: Claude 3.5 Sonnet or Gemini 2.5 Pro preferred for Dyrne's voice.
10. **Grid Navigation**: Toolbox is a 3×4+ icon grid, not a tab bar. Every sub-screen has a back button (← Back).
11. **Commercial License Safety**: All deps must be MIT/BSD/Apache. AGPL packages (like sweph-wasm) require commercial license purchase.
12. **PWA**: Manifest + icons + standalone display. Offline-capable divination tools.
13. **Code Backdrop Aesthetic** (inspired by napole0n.ai): The app background should feel like a terminal that's alive. Use `body::after` with faint grid lines (gold, ~3.5% opacity) to create a code-editor wallpaper effect. All panels use `backdrop-filter: blur(16px)` with semi-transparent dark backgrounds for true glassmorphism. Specular highlight gradients on panel tops. The shuffle animation embodies "as above, so below" — terminal code (CSPRNG numbers) visible above, card deck shuffling below. This is the reality-hacking aesthetic: the technical layer is exposed as part of the ritual, not hidden.

## DYRNE'S VOICE
- Dyrne speaks in `monospace` (Menlo) in the chat kernel to distinguish system logic from user narrative.
- Passive-aggressive or direct system warnings: "This is not a conversation. It's an operation."
- Never explains the system. Only speaks to the user.

## COLORS (updated 2026-06-23)
- BG: #08080c | Surface: #101018 | Card: #16161f | Border: #1c1c2c
- Text: #e8e6e3 | Muted: #7a7a8a | Gold: #c9a84c | Red: #8b2252

## PHYSICAL CARD ENTRY UX (mandatory pattern)
When user wants to log a reading from their physical deck:
1. User selects spread (1/3/5 cards)
2. User enters optional question + category
3. For each position: tap the slot → search card by name → pick card → choose upright/reversed
4. Auto-advance to next empty position
5. All cards placed → "Continue" button → Spread Result screen
6. Same post-draw flow: chat with Dyrne or save to journal with note

## AUTO-TAG PATTERN (mandatory for all journal/working log entries)
Every reading and working log entry MUST be automatically tagged with:
- Moon phase (e.g., "Waxing Crescent")
- Moon sign (e.g., "Scorpio")
- Moon illumination percentage
- Current planetary hour (e.g., "Mercury")
No manual input required — calculate from current date/time at moment of creation.
Display tags as monospace badges on each entry.

## ANTI-PITFALLS
- **No Python http.server on port 3000.** Port 3080 works.
- **No Expo.** Scrapped. Vite+React only.
- **No `&` inside terminal command strings.** Always fails. Use `write_file` tool instead for complex content.
- **No nested backticks in JSX arrays.** Use string concatenation.
- **Always include `path` in `write_file`.** Both `path` and `content` are required fields.
- **When asked for opinions/naming: RESEARCH FIRST.** Never answer blindly.
- **When memory is near full (>85%), proactively trim stale entries.**
- **NEVER `rm -rf * .[^.]*` in a directory with uncommitted work.**
- **ALWAYS verify `git remote -v` after project creation.**
- **Heredocs fail with `&` in content.** Use `write_file` tool for files containing JSX `&&`.
- **Do NOT waste time on deployment tunnels from old sessions.** Current setup: port 3080 + localtunnel works.
- **Don't skip research. Don't skip quality gate. Build one feature at a time.**
- **`write_file` works for large JSX files.** Verified: wrote BackgroundCanvas.tsx (22KB, 500+ lines) cleanly. Verify with `head -5`, `wc -l`, and `npm run build`.
- **Handshake must include:** name, birth date (segmented selectors, NOT text field), birth time (optional, with checkbox toggle), location (searchable dropdown with city+timezone database), sequential reveal (not all fields at once).
- **Navigation must be toolbox grid**, not tab bar. Every sub-screen has a back button.
- **Location must auto-detect timezone** from city database for accurate natal chart calculations.
- **All deps must be MIT-safe for commercial use.** Check licenses before adding any npm package.
- **READ THE SPEC FIRST.** Before building ANY feature, read the relevant spec section completely. The spec explicitly defines architecture (e.g., "directed flowchart, not free-form node canvas"). Building without reading = rework.
- **CLEAN UP OLD CSS.** When rewriting a component, remove ALL old CSS for previous versions. Don't let old styles accumulate. Use `grep -n "COMPONENT_NAME" src/styles.css` to find all related styles, then truncate and rewrite.
- **SPREAD DESIGNER = directed flowchart.** Per spec §3: rectangles for positions (#7eb8c4), diamonds for branch/gate/switch, specific edge colors per type. Two views: Design (flowchart) + Layout (reading preview). NOT a whiteboard, NOT a table, NOT a free-form canvas.
- **REACT FLOW for directed flowcharts.** Use @xyflow/react with custom node types. Bundle cost: ~200KB. Acceptable for web-only feature. Mobile gets NL interface + static SVG preview per spec.

## TAROT ARCHITECTURE (mandatory — do NOT create separate tarot screens)

**Single entry point principle:** There is ONE 🃏 Tarot button in the toolbox. It opens a **Tarot Menu** screen that lets the user choose which tarot activity they want. Do NOT create separate toolbox items for draw, physical entry, spread builder, or reading table.

**Tarot Menu options:**
1. 🎴 **Draw Cards** — CSPRNG shuffle with visible code backdrop
2. ✋ **Physical Reading** — log cards from real deck
3. ⬡ **Build Spread** — design custom spreads
4. 🖥 **Reading Table** — visual table with flippable cards

**Draw flow (3 phases):**
1. Setup: spread selection, question, category
2. Shuffle: CSPRNG numbers spin continuously in terminal above, cards shuffle visually below. User taps "Stop & Draw" to freeze — shuffle does NOT auto-stop.
3. Reveal: cards shown as backs, tap each to flip (3D CSS flip animation). All revealed → Continue button.

**Post-draw (always the same):** Spread Result screen with all cards shown. Two actions: 💬 Chat with Dyrne, or 📝 Add note & save to journal (with auto-tags: moon phase, moon sign, illumination, planetary hour).

**Physical Entry flow:** Choose spread → for each position tap slot → search card by name → pick upright/reversed → auto-advance to next empty position → all placed → Continue → same Spread Result screen.

**Spread Builder = actual flowchart:** Connected nodes with arrows, not a flat list. Each node has: colored connector bar, type badge, label. Condition nodes show YES/NO branches. Add steps via buttons at bottom. Nodes are deletable with ✕.

**Reading Table = actual table with real cards:** Dark radial gradient surface. Cards laid out as physical objects (90×130px). Tap → 3D flip animation reveals face. Tap again → selects card (gold glow border) and shows full reading below. Draw/Redraw/Clear buttons. NOT a placeholder.

**Shuffle animation must run continuously** through all 78 cards until user taps "Stop & Draw". Never auto-stop. The CSPRNG numbers keep spinning in the terminal display above while cards move below.

## TAROT DRAW UX (mandatory pattern)
1. **Setup phase:** User selects spread (1/3/5 cards), enters optional question, picks category
2. **Shuffle phase:** CSPRNG numbers spin continuously in terminal display above. Card deck shuffles visually below. Shuffle runs through ALL 78 cards and does NOT stop on its own. User must tap "Stop & Draw" to freeze. Accelerating pace (80ms → 25ms per card).
3. **Reveal phase:** Cards shown as backs. User taps each to reveal (3D CSS flip). All cards revealed → "Continue" button appears.
4. **Result phase:** All cards shown with meanings. Two actions: 💬 Chat with Dyrne, or 📝 Add note & save to journal.

## SPREAD BUILDER UX (mandatory pattern)
- Actual flowchart with connected nodes and arrows — NOT a flat list
- Each node: colored connector bar (gold gradient), type badge (monospace uppercase), label
- Condition nodes show YES (green) and NO (red) branches
- Steps added via buttons at bottom, appear as connected flowchart nodes going downward
- Each step deletable with ✕ button
- Arrow connectors (↓) between nodes
- Save button persists spread definition
- Connects to Reading Table where spreads are executed

## TIMEZONE HANDLING
- City database maps city names to IANA timezone strings
- When user selects a city, timezone is stored with profile
- Natal chart calculations use the timezone for accurate house divisions
- 30+ cities included: London, New York, LA, Tokyo, Sydney, Mumbai, Dubai, Singapore, etc.
- For cities not in database, fall back to UTC with warning to user
## WRITE_FILE RELIABILITY

`write_file` CAN handle large JSX files correctly. Successfully wrote BackgroundCanvas.tsx (22KB, 500+ lines of TSX) with clean build output. Use the standard verification workflow:
1. Write the file
2. Verify with `head -5` and `wc -l`
3. Run `npm run build` to confirm compilation

**Fallback if write_file truncates or corrupts:** Use bash heredoc approach:
```bash
cat > /path/to/file.tsx << 'EOF'
// content
EOF
```

**HEREDOC LIMITATION**: Terminal heredocs (`cat << 'EOF'`) FAIL when bash interprets special chars. For content with backticks or complex shell chars, `write_file` is MORE reliable than heredoc.

**For JSX object expressions**: `style={{color: C.gold}}` is CORRECT (outer `{}` = JSX expression, inner `{}` = object literal). Don't "fix" legitimate double braces.

## DATA TYPE PROPERTY REFERENCE

Know your types — easy to confuse when writing screens:
- **`TarotCard`** (from `src/data/cards.ts`): `.upright` / `.reversed` (NOT `.meaning` / `.reversedMeaning`)
- **`Rune` / `CastRune`** (from `src/data/futhorc.ts`): `.meaning` / `.reversedMeaning` (different from TarotCard!)
- **`DrawnCard`** (from `src/utils/spread-engine.ts`): extends TarotCard + `.orientation` / `.positionId` / `.positionName`
- **`FullGematriaResult`** (from `src/utils/gematria.ts`): `.englishOrdinal` / `.englishReduced` / `.hebrew` / `.hebrewReduced` / `.greek` / `.agrippa` / `.crossings`
- **`NumerologyProfile`** (from `src/utils/numerology.ts`): `.lifePath` / `.expression` / `.soulUrge` / `.personality` / `.maturity` / `.bridge` / `.arcana` / `.personalYear` / `.personalMonth` / `.personalDay` / `.karmicDebts` / `.masterNumbers`
- **`Reading`** (from `src/utils/storage.ts`): also has `.category` / `.tags` / `.isFavorited` / `.outcome` fields

**Correct tarot meaning access:** `card.orientation === 'reversed' ? card.reversed : card.upright`

## NPM INSTALL WITHOUT ROOT

When `npm install -g <pkg>` fails with permission errors:
```bash
npm install -g <pkg> --prefix /opt/data/local
# Binary will be at /opt/data/local/bin/<cmd>
```

## GENERATEPROFILE INPUT FORMAT

`generateProfile()` takes `{ fullName: string, birthDate: "YYYY-MM-DD", currentDate?: "YYYY-MM-DD" }`. If birthDate is invalid or missing, pass a fallback like `'2000-01-01'` — don't pass empty strings or malformed dates.