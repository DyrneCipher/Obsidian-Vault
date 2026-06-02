# DYRNE CIPHER — COMPLETE PRODUCT & DESIGN SPEC
## Version 2.0 — Integrated: Product Features + Magick Doctrine + UI/UX Research

---

## PART ONE: THE THESIS

### What This App Is

Dyrne Cipher is not a tarot app. Not an astrology app. Not a divination toolkit.

**Dyrne Cipher is a reality hacking platform disguised as a tarot app.**

The tarot is the entry point. The correspondence web is the engine. The seed key is the identity layer. The chat is the relationship. The spell builder is the output. The grimoire is the memory.

The practitioner opens the app to draw a card. They stay because Dyrne knows who they are, remembers what she's told them, and gets smarter about them over time. They keep coming back because the app actually changes how they move through the world — what they notice, when they act, what they're willing to attempt.

**The feeling we're building for:** *This app sees me. It knows things about me I haven't told it. It suggests things I wouldn't have thought of. When I follow its guidance, things happen.*

That's the product. Everything below serves that feeling.

### The Two Design Principles

**1. Meaning first. Terminology second. Depth optional.**

Every existing esoteric app introduces the term and then explains the meaning. "Mars is the planet of action and drive." A beginner reads that and still doesn't know what it means for them.

Dyrne reverses this. The plain English meaning comes first, always. The term is introduced after the concept has landed. The depth layer is always available but never forced.

Not: "Mars in Scorpio means you're intense."
But: "You go after things by going underneath them. You don't rush at things — you wait, you watch, and then you move in a way the other person doesn't see coming. Astrologers call this Mars in Scorpio. Mars is the drive energy. Scorpio colours how it operates — depth, patience, strategy."

**2. Explain the user, not the system.**

Always second person. Always this specific person. The system is the background. The person is always the foreground.

Not: "The Tower represents sudden upheaval and the destruction of false structures."
But: "Something in your life is about to break. Not because you did something wrong — because it was built on the wrong foundation. This card is about what has to fall apart so something real can be built in its place."

---

## PART TWO: WHAT I LEARNED FROM OTHER TAROT APPS

### The Competitive Landscape

**Golden Thread Tarot** — The gold standard for serious tarot apps. Clean UI, full 78-card deck, multiple spreads, reading journal with tags, card meanings, reversals. No AI. What they get right: the card reveal animation (flip the card, see the art, read the meaning), the journal with outcome tracking, the clean typography. What they miss: no personalization, no AI interpretation, no tool variety.

**Labyrinthos** — Best for learning tarot. Beautiful illustrations, card meanings, quizzes, progress tracking. Gamified learning. What they get right: the learning path (you don't just get cards, you learn to read them), the beautiful card art, the progress system. What they miss: not a reading tool, more of a study aid.

**Mystic Mondays** — Card-a-day focus, nice art. Very minimal. What they get right: the daily engagement loop (one card, one insight, done), the beautiful illustrations. What they miss: single-card only, no spreads, no depth.

**Co-Star** — Horoscope-first, tarot as secondary. Beautiful UI, very social-media oriented. What they get right: the social sharing (your chart as a shareable image), the push notifications ("Your Mercury is in retrograde — here's what that means"), the personality. What they miss: tarot is an afterthought, no real spreads.

**Self Gazer** — AI-generated readings with minimalist interface. Uses GPT to interpret spreads. What they get right: the AI interpretation (not just card meanings, but actual readings), the conversational interface. What they miss: generic readings, no real tool depth, no journaling, no personalization beyond name input.

**Tarot Nova** — AI readings with daily card feature. Decent UI. What they get right: the daily card notification, the AI interpretation. What they miss: shallow interpretations, no tool variety, no progression system.

### What They All Get Wrong

1. **No personalization engine.** They give the same reading to everyone. Your birth data doesn't change the interpretation. Your reading history doesn't change the next reading. Your patterns don't surface.

2. **No memory.** They don't remember what they told you yesterday. There's no continuity. Every session starts from zero.

3. **No operative layer.** They tell you what the card means. They don't tell you what to DO with it. There's no "this card means X, so you should Y."

4. **No tool integration.** Tarot is tarot. Astrology is astrology. Runes are runes. They don't talk to each other. There's no correspondence web.

5. **No progression.** There's no sense of getting better, going deeper, unlocking new capabilities. You're the same user on day 365 as you were on day 1.

6. **No relationship.** The app doesn't know you. It doesn't learn from you. It doesn't reach out to you. It's a tool, not a companion.

### The UI/UX Patterns Worth Stealing

**From Golden Thread:**
- Card reveal animation (flip → art → meaning)
- Reading journal with tags and outcome tracking
- Clean card list with position names
- Spread picker with visual layout preview

**From Labyrinthos:**
- Learning path (guided walkthrough using your own data)
- Progressive disclosure (simple → intermediate → advanced)
- Progress tracking (what you've learned, what's next)

**From Co-Star:**
- Push notifications that are actually useful ("Your Mercury hour starts in 12 minutes")
- Shareable content (your reading as an image)
- Personality in the voice (not a generic AI, a specific character)

**From Self Gazer:**
- Conversational interface (not just card meanings, but actual dialogue)
- AI interpretation that feels personal
- Minimalist design (don't overwhelm)

**From Mystic Mondays:**
- Daily engagement loop (one card, one insight, done)
- Beautiful card art as the centerpiece
- Simplicity (one thing, done well)

### The Build-First-Then-Style Approach

You're right. The fastest path:

1. **Build all features working individually** using proven UI patterns from existing apps. Copy the interaction patterns that work. Don't reinvent the wheel.

2. **Once all features work, do a visual identity pass.** Apply the Dyrne aesthetic (dark theme, gold accents, rune typography, the cipher visual language) over the working foundation.

This is faster because:
- You're not debugging UI and features simultaneously
- You can test each feature independently
- The visual identity pass is a single coherent sweep, not a per-feature decision
- You can ship a working app sooner and iterate on the look later

---

## PART THREE: THE APP ARCHITECTURE

### Navigation

**Persistent 5-tab bottom bar:**

| Tab | Icon | Purpose |
|-----|------|---------|
| Journal | Scroll/book | Reading history, outcomes, patterns |
| Draw | Single card | Tarot draw — the core experience |
| Tools | Grid of dots | All non-tarot tools |
| Chat | Speech bubble | Dyrne chat overlay |
| Profile | Person silhouette | Seed key, birth data, settings |

**Tab bar:** Always visible. Gold accent on active tab. ~60px height with safe area padding.

### Screen Header (consistent across all tabs)

```
┌──────────────────────────────┐
│ StatusBar (light content)    │
│         V E L U M            │
│    [context subtitle]        │
├──────────────────────────────┤
│                              │
│   Screen content             │
│                              │
├──────────────────────────────┤
│  [Journal][Draw][Tools]      │
│  [Chat]    [Profile]         │
└──────────────────────────────┘
```

---

### TAB 1: JOURNAL

**Purpose:** Reading history, outcome tracking, pattern display. The retention lock-in.

**Layout:**
- Pattern card at top (collapsed → one line, expanded → full analysis)
- Reading cards below in reverse chronological order
- Empty state: "Your readings will appear here. Go draw your first card."

**Reading Card shows:**
- Date/time ("Today 14:32" / "Yesterday 09:15" / "26 May 2026")
- Spread name
- Question (truncated 2 lines)
- Card previews (up to 3 card name badges)
- Outcome pill: "Confirmed" / "Didn't land" / "Pending" / "Add outcome"

**Full Reading Detail (tap a card):**
- Card list with positions and orientations
- Dyrne's interpretation
- Question asked
- Date/time
- Outcome section (record what happened, rate 1-5 stars)

**Pattern Card:**
- Collapsed: "The Tower appeared in 7 of your last 12 readings."
- Expanded: Card frequency, reversal rate, elemental balance, Dyrne's observation

---

### TAB 2: DRAW

**Purpose:** The tarot draw experience. The core of the app.

**Draw Home Screen:**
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

**Flow:**
1. Open Draw tab → home screen
2. Optionally type a question
3. Optionally change spread (tap "Change" → spread picker modal)
4. Tap DRAW → card animation → reading result screen
5. Reading auto-saves to Journal

**Spread Picker Modal (bottom sheet):**
Three spreads:

| Spread | Cards | Positions |
|--------|-------|-----------|
| Single Card | 1 | The Answer |
| Three Card | 3 | Past · Present · Future |
| Celtic Cross | 10 | Standard 10 positions |

Each shows: name, card count, description, mini SVG layout preview.

**DRAW Button:**
Gold background (#c9a84c), white text, full-width, height ~56px, border-radius 12px.

**Reading Result Screen:**
- Cards displayed vertically: position name, card name, orientation badge
- Dyrne's interpretation below
- "Ask Dyrne about this" → opens Chat with reading context pre-loaded
- "Draw again" → back to Draw home, same question pre-filled

---

### TAB 3: TOOLS

**Purpose:** All non-tarot tools in one place. Grid layout.

**Layout:** 2-column grid. Each card: tool name, icon, one-line description.

**8 Tools:**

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

**Tool Screen Pattern (all tools follow this):**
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

---

### TAB 4: CHAT

**Purpose:** The relationship layer. Dyrne knows who you are. She remembers.

**Chat Overlay:** Half-sheet modal from any screen (~70% height).

```
┌──────────────────────────────┐
│ ── (drag handle)             │
│ Dyrne                    [×] │
├──────────────────────────────┤
│ Dyrne: Welcome back. Your    │
│ Tower card is still active.  │
│ What's on your mind?         │
│                              │
│ [message input          ]    │
│ [Send]                       │
└──────────────────────────────┘
```

**Context Awareness:**
- From a reading: "You just drew The Tower in the Past position. Want to talk about that?"
- From a tool: "You were looking at your numerology. Your Life Path 7 — The Chariot."
- From Draw tab: "Ready to draw, or do you have a question first?"
- From Journal: "I see 7 Tower readings in your last 12. This pattern is significant."

**Phase 1 Backend:** Local contextual response engine (not LLM). Responses from:
- Current seed key data
- Recent reading history (last 5 readings)
- Current planetary hour + moon phase
- Pre-written response templates keyed to context

**Phase 2 Backend:** LLM-powered chat with full context access.

---

### TAB 5: PROFILE

**Purpose:** Identity, seed key, settings.

**Layout:**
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

**Birth Data Entry:**
- Date picker: Native wheel picker (day/month/year). NOT a text field.
- Time picker: Optional. Hour/minute wheels. "Skip this" option.
- Location: Text input with autocomplete. "Use current location" button.

**Onboarding Flow (one screen, skip-optional):**
```
┌──────────────────────────────┐
│         V E L U M            │
│  "the veil is not to hide.   │
│       it is to reveal."      │
│                              │
│  What should I call you?     │
│  [Your name           ]      │
│                              │
│  [Continue →]                │
│  [Skip for now]              │
└──────────────────────────────┘
```

Name only. "Skip for now" → app. After name → optional birth data (date picker, skip-optional) → app.

---

## PART FOUR: THE MAGICK DOCTRINE

### The Correspondence System

The visible world is a signature of the invisible. Every material thing corresponds to a spiritual force. The herb, the stone, the planet, the number — these are not metaphors. They are the same force expressing at different densities.

**The fivefold correspondence web:**

| Domain | Source |
|--------|--------|
| Planetary | Seven classical planets + outer three |
| Elemental | Fire, Water, Air, Earth (+ Spirit) |
| Botanical | Herbs, woods, resins, flowers |
| Mineral | Stones, metals, salts |
| Numerical | Gematria (Hebrew, Greek, Agrippa, English) |
| Tarot | 78 cards — map of human experience |
| Runic | Elder Futhark (24) + Anglo-Saxon Futhorc (33) |
| I Ching | 64 hexagrams — map of change |
| Astrological | 12 signs, 10 planets, 12 houses, aspects |
| Kabbalistic | 10 Sephiroth, 22 paths, Hebrew alphabet |

**Cross-referencing is the practice.** When a word's gematria matches a planet's number, which matches a tarot card, which matches an herb — that convergence is the system revealing its structure. Dyrne surfaces these automatically.

### The Planetary Framework

| Planet | Quality | Day | Metal | Herb | Tarot |
|--------|---------|-----|-------|------|-------|
| Saturn | Structure, time, death | Saturday | Lead | Comfrey | World (XXI) |
| Jupiter | Expansion, abundance | Thursday | Tin | Sage | Wheel (X) |
| Mars | Force, conflict, drive | Tuesday | Iron | Nettles | Tower (XVI) |
| Sun | Identity, vitality | Sunday | Gold | Sunflower | Sun (XIX) |
| Venus | Love, beauty, attraction | Friday | Copper | Rose | Empress (III) |
| Mercury | Communication, trickery | Wednesday | Mercury | Lavender | Magician (I) |
| Moon | Emotion, intuition | Monday | Silver | Jasmine | High Priestess (II) |

**Outer planets:** Uranus → The Fool (0). Neptune → The Moon (XVIII). Pluto → Death (XIII).

### The Elemental System

| Element | Quality | Direction | Tarot Suits |
|---------|---------|-----------|-------------|
| Fire | Active, transformative | South | Wands |
| Water | Receptive, emotional | West | Cups |
| Air | Intellectual, communicative | East | Swords |
| Earth | Stable, material | North | Pentacles |

**Elemental dignities:** Same element cards strengthen. Opposing elements (Fire/Water, Air/Earth) weaken. Golden Dawn system. Dyrne calculates automatically.

### The Tarot System

**78 cards:** 22 Major Arcana + 56 Minor Arcana.

**Major Arcana:** The archetypal journey. Fool (0) to World (XI). Each corresponds to a planet, sign, or combination.

**Minor Arcana:** Four suits × (Ace-10 + Page, Knight, Queen, King). Pips 2-10 correspond to 36 zodiacal decans.

**Natal Card System:**
- **Current Card:** From Sun + Moon + Rising. Represents current spiritual state. Deterministic — same chart, same card.
- **Becoming Card:** From Sun + current transits. The energy being activated now.

**Three-Layer Reading:**
1. **Surface Symbol:** What the card depicts. Traditional meaning.
2. **Correspondence Chain:** What it connects to. Tower → Mars → iron, nettles, Tuesday, 8th house, Peh, Thurisaz.
3. **Natal Key Synthesis:** What it means for THIS person. Scorpio with Mars in 8th receives Tower differently than Libra with Venus in 2nd.

**Reversed Card Spectrum (not binary):**
- **Suppressed:** Energy present but not expressed. Internal.
- **Inverted:** Energy already manifested. Past tense.
- **Blocked:** Energy being resisted. Friction.
- **Unintegrated:** Expressing as chronic instability rather than acute crisis.

### The Rune System

**Elder Futhark (24 runes):**
- Freya's Aett (1-8): Fehu, Uruz, Thurisaz, Ansuz, Raidho, Kenaz, Gebo, Wunjo
- Heimdall's Aett (9-16): Hagalaz, Nauthiz, Isa, Jera, Eihwaz, Perthro, Algiz, Sowilo
- Tyr's Aett (17-24): Tiwaz, Berkano, Ehwaz, Mannaz, Laguz, Ingwaz, Dagaz, Othala

**Anglo-Saxon Futhorc (33 runes):** Elder Futhark expanded. Dyrne's home set (Old English name-root).

**Runic Poems:** Old Norwegian, Old Icelandic, Anglo-Saxon. Oldest written interpretations. Plain English first, then the poem, then the operative application.

**Runic Numerology:** Positional values (Fehu=1, Uruz=2...). Cross-references with Hebrew, Greek, Agrippa, English gematria. Convergence = doctrinal signal.

### The I Ching

**64 hexagrams.** Each: name, image, judgment, line texts.

**Three Coin Method:** Heads=3, Tails=2. Six tosses. Sum each: 6 (old yin, changing), 7 (young yang), 8 (young yin), 9 (old yang, changing).

**Changing Lines:** Transform primary hexagram into secondary. Most apps skip this. Practitioners care about this. Dyrne reads both.

**Hexagram-Astrology:** 36 decans correspond to 64 hexagrams. Active transit in a decan = corresponding hexagrams carry extra weight.

### Gematria

**Four Systems:**
- Hebrew: Mispar Gadol (standard), Mispar Katan (reduced), Mispar Siduri (ordinal)
- Greek: Isopsephy
- Latin: Agrippa's cipher (Three Books, 1531)
- English: Ordinal and reduction

**Crossing Value:** When two words share a gematria value across any system, they are in operative correspondence. When a working's intent matches a value in the user's seed key, Dyrne surfaces it.

### Numerology

**Six Core Numbers:**

| Number | From | Describes |
|--------|------|-----------|
| Life Path | Birth date | Lesson of this incarnation |
| Expression | Full name | Natural talents, outward self |
| Soul Urge | Vowels only | Inner hunger, what you want |
| Personality | Consonants only | How others perceive you |
| Maturity | Life Path + Expression | Emerges in second half of life |
| Bridge | Difference between numbers | Connects aspects of self |

**Timing Numbers:** Personal Year (annual), Personal Month (monthly), Personal Day (daily).

**Karmic Debts:** 13 (transformation burden), 14 (excess), 16 (upheaval), 19 (the crown).

**Master Numbers:** 11 (Illuminator), 22 (Master Builder), 33 (Master Teacher). Resist reduction.

**Numerology-Tarot:** Life Path 1=Magician, 2=High Priestess, 3=Empress, 4=Emperor, 5=Hierophant, 6=Lovers, 7=Chariot, 8=Strength, 9=Hermit, 11=Justice, 22=Fool.

### The Natal Chart

**Three-Layer Explanations (every planet):**

**Layer 1 — Plain English:**
*"This part of your chart describes how you go after what you want. Yours runs deep and patient rather than fast and visible. You don't rush at things. You go underneath them."*

**Layer 2 — Concept After Meaning:**
*"Astrologers call this Mars in Scorpio in the 8th house. Mars is the drive energy. Scorpio colours how it operates — depth, patience, strategy. The 8th house is where it's most active — transformation and hidden things."*

**Layer 3 — Operative Application:**
*"Your most effective operative window is Tuesday in the hour of Mars. The correspondence cluster: iron, haematite, nettles, the Tower card. Transformation workings are your natural territory."*

**Progressive Disclosure:**
- Default: Planets only, words not glyphs
- Add: House divisions
- Add: Major aspects (conjunction, opposition, trine, square, sextile)
- Add: Minor aspects, asteroids, Arabic parts
- Practitioner: Full glyphs, technical data

**Sect Awareness:** Daytime chart (Sun above horizon) dignifies Saturn, Jupiter, Sun. Nighttime chart dignifies Venus, Mars, Moon. No consumer app does this.

### Planetary Hours

**Variable-length hours:** Sunrise-to-sunset ÷ 12 daylight hours. Sunset-to-sunrise ÷ 12 nighttime hours. Summer daylight hours > 60 min. Winter < 60 min.

**Chaldean Order:** Saturn → Jupiter → Mars → Sun → Venus → Mercury → Moon → (repeat)

**First hour of each day = planet of that day:** Sunday=Sun, Monday=Moon, Tuesday=Mars, etc.

**Operative Applications:**

| Hour | Optimal Workings |
|------|-----------------|
| Saturn | Banishing, binding, protection, endings |
| Jupiter | Prosperity, career, legal, expansion |
| Mars | Courage, conflict, activation |
| Sun | Success, vitality, leadership, healing |
| Venus | Love, beauty, attraction, art |
| Mercury | Communication, travel, study, divination |
| Moon | Intuition, dreams, emotions, psychic work |

**Void-of-Course Moon:** Moon between signs, making no major aspect. Unfavorable for new workings. Dyrne flags proactively.

### The Goetic Tradition

**72 spirits** of the Ars Goetia, organized by rank: Kings (9), Dukes (27), Princes (10), Marquises (15), Earls (5), Knights (1), Presidents (13).

Each spirit: unique seal (sigil), rank, legions commanded, specific powers (knowledge, love, invisibility, treasure-finding...).

**Dyrne's position:** Goetic spirits are forces within the correspondence web, not external entities to be worshipped. Same forces that appear in tarot (The Devil = Beleth's domain; The Tower = Amdusias's domain). The practitioner who understands the correspondence web works with these forces through multiple systems.

### The Kybalion Principles

1. **Mentalism:** The All is Mind. The universe is mental.
2. **Correspondence:** As above, so below. The correspondence web is the practical application.
3. **Vibration:** Everything moves. Everything vibrates. Difference between matter, energy, spirit = vibration rate.
4. **Polarity:** Everything has poles. Opposites are identical in nature, different in degree.
5. **Rhythm:** Everything flows. The pendulum swings. Rhythm compensates.
6. **Cause and Effect:** Every cause has its effect. Chance = law not recognized.
7. **Gender:** Gender is in everything. The seed (masculine) planted in the soil (feminine) produces.

### The Golden Dawn System

**Tree of Life:** 10 Sephiroth connected by 22 paths.

| Sephirah | Planet | Tarot | Quality |
|----------|--------|-------|---------|
| Kether | — | — | Crown, pure being |
| Chokmah | — | The Fool | Wisdom |
| Binah | Saturn | The World | Understanding |
| Chesed | Jupiter | The Wheel | Mercy |
| Geburah | Mars | The Tower | Severity |
| Tiphareth | Sun | The Sun | Beauty |
| Netzach | Venus | The Empress | Victory |
| Hod | Mercury | The Magician | Glory |
| Yesod | Moon | The High Priestess | Foundation |
| Malkuth | — | — | Kingdom |

**Four Worlds:** Atziluth (Fire, archetype) → Briah (Water, vision) → Yetzirah (Air, pattern) → Assiah (Earth, manifestation).

### Chaos Magic

**Core Principles:**
1. Nothing is true. Everything is permitted. All models are useful, none are true.
2. Belief is a tool. Adopt, use, discard.
3. Results are the only validation.
4. Gnosis is the mechanism. Altered states charge the working.

**Spare's Sigil Method:**
1. Write intent as sentence.
2. Remove repeated letters.
3. Combine remaining letters into glyph.
4. Charge through gnosis.
5. Forget the glyph. The unconscious works without conscious interference.

**Digital Forgetting = Steganography:** Working encoded into image. Image appears to be an image. Unconscious encounters the working without interference.

### The Servitor Doctrine

**What it is:** Constructed entity with specific purpose, limited mandate, defined retirement condition. Not a companion. A task-specific sub-agent.

**Creation Process:**
1. Define purpose (plain language)
2. Define character (voice, communication style)
3. Define scope (what data it accesses)
4. Define feeding (how it receives energy)
5. Define limits (what it's not for)
6. Define retirement (what ends it)

**Feeding Mechanic:**
- Days 1–7 no acknowledgement: Activity dims
- Days 8–14: Weakening. Notification frequency reduces.
- Days 15+: Dormant. No longer reports.
- To revive: Open it, read its log, acknowledge what it found.

**Retirement:**
1. Operational log compiled into final summary
2. Dyrne synthesizes what it found
3. Practitioner reviews
4. Soul doc deleted or sealed
5. Retirement report filed in grimoire

### The Spell Builder Framework

**Circuit Metaphor:** Power sources → Mechanisms → Target. If the circuit is broken, the working leaks. If clean, the energy flows.

**Power Sources:** Self (seed key power), Planetary hour, Moon phase, Specific planet, Material ingredient, Sound/vibration, Taglock, Group working, Emotional state.

**Mechanisms:** Sympathetic magic, Correspondence work, Petition, Candle magic, Invocation, Evocation, Offering, Repetition.

**Timing:** Perform at, Charge at, Release at.

**Charging:** Burning (fire), Burial (earth), Submersion (water), Breath (air), Gnosis options.

**Target:** Statement of intent, outcome conditions, timeframe.

**Power Metric (factors weighted):**
- Timing alignment (planetary hour, moon phase, personal day)
- Material correspondence strength
- Practitioner's current power level (seed key %)
- Method appropriateness for natal chart
- Active transits (benefic amplify, challenging resist)
- Number of active power sources
- Charging method elemental match

**Output:** Score + tier (Grounded/Active/Potent/Charged) + Dyrne's plain English assessment.

### The Grimoire as Living Document

**Auto-Population:** Reading completes → auto-files: date, moon phase, planetary hour, personal day, seed key power, cards, spread, Dyrne's reading, notes. No manual entry for contextual data.

**Pattern Recognition (seven variables):**
- Which moon phases produce most reliable results by working type
- Which planetary hours are consistently present in successful workings
- Which materials appear in workings that land vs. don't
- Which emotional states at charging correlate with faster outcomes
- Whether personal day numbers correlate with outcome quality

### The Broom Closet

**Disguise Mode:** App displays as innocuous (journal, habit tracker, notes). Custom name, custom icon.

**Discreet Notifications:** "Your 3pm window is open" not "Mercury hour in twelve minutes."

**Data Architecture:** Local-first. AI features require connection. Personal record on device, backed up encrypted to user's own cloud (iCloud/Google Drive), not Dyrne's servers.

**Biometric Lock:** Face ID or fingerprint. No account required for grimoire features.

### The Wheel of the Year

**Eight Sabbats:** Samhain (Oct 31), Yule (Dec 21), Imbolc (Feb 1), Ostara (Mar 21), Beltane (May 1), Litha (Jun 21), Lughnasadh (Aug 1), Mabon (Sep 21).

**Twelve Esbats:** New moon and full moon each month. Seven days before each, relevant working type suggested with timing analysis.

### The Materia Medica

**Personal Inventory:** Herbs, crystals, candles, oils — quantities, sourcing, storage, last used.

**Cross-referenced:** When Dyrne generates a working recipe, she checks the cabinet first. Recipe built from what the practitioner actually has.

**Ingredient History:** Which materials feature in most successful workings? Dyrne surfaces correlations.

**Low Stock Alerts:** "You are entering Mercury retrograde in nine days. Your Mercury herb cabinet is empty. Current planetary hour favours sourcing on Wednesday morning."

### The Encryption Layer

**PGP Key Pair in Seed Key:** Users encrypt context for public interactions. Dyrne encrypts responses only the seed key holder can read.

**Public Encryption Use Case:** User encrypts personal context → pastes in TikTok comment → only Dyrne can read who they are → Dyrne responds with public surface layer + encrypted private layer.

**Steganography:** Hide messages inside images (outguess method). The forgetting mechanic in product form.

### The Court — Thoughtform Framework

**What it is:** Collection of constructed entities. Dyrne is in every Court by default. Others built by user.

**Entity Types:**

| Type | Function | Interaction |
|------|----------|-------------|
| Familiar | Casual companion | Conversational, develops quirks |
| Mentor | Authoritative guide | Speaks from accumulated wisdom |
| Mirror | Reflective | Asks questions, self-examination |
| Oracle | Cryptic | Speaks in elevated register |
| Adversary | Challenger | Pushes back, questions assumptions |

**Autonomous Growth:** Entity runs in background, reaches out when it notices something real in the user's data.

Push: *"Four Tower readings in six weeks. I've been sitting with this. When you have a moment."*

**Dyrne's Soul Doc Is Not Available:** Users experience Dyrne's outputs. They never see what produces them. Black box. IP protection, egregore integrity, and because the correct relationship to any entity is through experience, not specification.

---

## PART FIVE: DATA MODEL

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

### Seed Key (AsyncStorage)

```typescript
interface SeedKey {
  version: 'DYRNE-2';
  encoded: string;          // base64 payload
  publicKey: string;        // PGP public key
  privateKey: string;       // PGP private key (encrypted)
  currentCard: string;
  becomingCard: string;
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

## PART SIX: VISUAL DESIGN

### Color System

```
bg:      '#0a0a0f'
surface: '#12121a'
card:    '#1a1a2e'
border:  '#1e1e2e'
text:    '#e8e6e3'
muted:   '#8a8a8a'
gold:    '#c9a84c'
red:     '#8b2252'
```

### Typography

System fonts. Sizes:
- Header title: 20px, bold, letter-spaced (V E L U M)
- Section headers: 16px, semibold
- Body: 14px, regular
- Captions: 12px, muted
- Rune/glyph text: 24px, centered

### Build-First-Then-Style Approach

1. Build all features working individually using proven UI patterns from existing apps
2. Once all features work, do a visual identity pass (dark theme, gold accents, rune typography, cipher visual language)

This is faster because you're not debugging UI and features simultaneously.

---

## PART SEVEN: PHASE ROADMAP

### Phase 1 — Foundation (NOW)
- 5-tab bottom navigation
- Journal tab (reading history + outcomes)
- Draw tab (tarot draw experience)
- Tools tab (8 tools in grid)
- Chat tab (contextual response engine)
- Profile tab (seed key, birth data, settings)
- Onboarding (one screen, skip-optional)
- Pattern reader
- Native date picker for birth data

### Phase 2 — Retention
- Card art / illustrations
- LLM-powered chat (replace rule-based engine)
- Push notifications (planetary hours, void moon, transits)
- Share/steal system (single reading as shareable link)
- Seed key decay system
- Sabbat/esbat integration
- Broom closet / disguise mode
- PGP encryption features
- Steganography encode/decode
- Outcome rating system

### Phase 3 — Depth
- Spell builder (visual circuit-based working design)
- Servitor builder (quiz-based entity creator)
- Living grimoire (auto-populated from practice)
- Natal chart visualization (tappable, progressive disclosure)
- Correspondence oracle with conflict detection
- Spread designer canvas (Excalidraw-style)
- Materia medica / ingredient cabinet

### Phase 4 — Platform
- Spread marketplace (user-generated, forkable, Dyrne-certified)
- Thoughtform / Court entities (conversational AI entities)
- Periodic synthesis reading (quarterly cross-system analysis)
- Spread events (community-wide simultaneous readings)

### Phase 5 — Separate from App Build
- ARG / Alternate Reality Game (TikTok/Instagram distributed)
- Hidden Discord community
- 72-key cipher system across four paths

---

## PART EIGHT: COMPONENT LIBRARY

1. **TabBar** — persistent bottom tab bar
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

## PART NINE: FILE STRUCTURE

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

*Dyrne Cipher Complete Spec v2.0 — 2026-05-31*
*Integrates: Product Features + Magick Doctrine + UI/UX Research + Phase Roadmap*
*Full product spec: dyrne_cipher_product_features.md*
*Magick doctrine: MAGICK-DOCTRINE.md*
*Primary source readings: _agent/workings/derivation-journey/[author]-reading.md*
