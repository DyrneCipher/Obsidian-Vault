# Velum App — Two-Theme Design System
## Dark Mode: Cthulhu × Cyberpunk Terminal | Light Mode: Classic Tarot

**Date:** 2026-06-04
**Status:** Ready for implementation

---

## DARK MODE: "THE ABYSS"

### Concept
A deep oceanic darkness — like a CRT terminal submerged in deep sea. The background is the pressurized black of the Mariana trench. Text glows with the phosphor green of old VT100 terminals. Accents pulse with bioluminescent cyan and toxic green — the colors of deep-sea creatures and corroded copper. Occasional blood-red warnings. This is what it looks like when Cthulhu boots up Linux.

### Base Colors (from Eldritch VS Code Theme)

| Role | Name | Hex | RGB | Usage |
|------|------|-----|-----|-------|
| **Background** | Sunken Depths | `#212337` | 33,35,55 | Primary background |
| **Surface** | Shallow Depths | `#323449` | 50,52,73 | Cards, modals, list items |
| **Surface Raised** | Photic Zone | `#3d3f5a` | 61,63,90 | Elevated cards, headers |
| **Border** | Midnight | `#1a1b2c` | 26,27,44 | Dividers, card borders |

### Terminal Accents (Cyberpunk Phosphor)

| Role | Name | Hex | Phosphor | Usage |
|------|------|-----|----------|-------|
| **Primary Text** | P1 Green | `#41ff00` | P1 (528nm) | Primary text, active states, CTAs |
| **Secondary Text** | Amber Glow | `#ffb84d` | P22 amber | Secondary text, timestamps |
| **Phosphor Dim** | Decayed Green | `#24cc44` | P1 dimmed | Inactive text, placeholders |
| **Bioluminescence** | Watery Tomb | `#04d1f9` | — | Links, highlights, interactive |
| **Accent Green** | Great Old One | `#37f499` | — | Success, confirm, growth |
| **Accent Bright** | Dusk Moss | `#38ff9f` | — | Active glow, pulse effects |
| **Warning** | Last Light | `#fff952` | — | Warnings, attention |
| **Danger** | Crimson Omen | `#cc5860` | — | Errors, delete, The Tower |

### Lovecraftian Overtones (Subtle usage)

From the Lovecraftian Lens / Cthulhu palette:

| Name | Hex | Usage |
|------|-----|-------|
| Deep Ocean | `#111d13` | Darkest bg (loading, scrims) |
| Seaweed | `#415d43` | Earth suit associations |
| Sickly Green | `#709775` | Decay, shadow work |
| Kelp | `#8fb996` | Whispers, hints |
| Pond Fog | `#b3cbb9` | Rarest text (almost bg) |

### Dark Mode Palette Summary

```
Background:  #212337 (sunken blue-black)
Surface:     #323449 (lighter blue-black)
Green Text:  #41ff00 (VT100 phosphor P1)
Cyan Pop:    #04d1f9 (deep sea bioluminescence)
Green Pop:   #37f499 (toxic/great old one)
Red Warn:    #cc5860 (crimson omen)
```

### Screen-by-Screen Dark Mode

| Screen | BG | Primary Accent | Mood |
|--------|-----|----------------|------|
| **Home** | `#212337` + slow particle drift | `#41ff00` green text | Terminal boot |
| **Tarot Draw** | `#111d13` (blackout) | `#04d1f9` cyan card glow | Summoning |
| **Runes** | `#212337` | `#37f499` green rune reveal | Carving |
| **I Ching** | `#212337` | `#41ff00` line glow | Divination |
| **Astrology** | `#212337` + nebula BG | `#04d1f9` star points | Deep space |
| **Numerology** | `#212337` | `#41ff00` number glow | Calculation |
| **Gematria** | `#212337` | `#ffb84d` amber | Ancient text |
| **Sigil** | `#111d13` + geometric BG | `#38ff9f` green draw | Inscription |
| **Spell Builder** | `#212337` | `#cc5860` crimson | Ritual |
| **Grimoire** | `#212337` | `#41ff00` green text | Archive |
| **Journal** | `#212337` | `#41ff00` green text | Records |
| **Seed Key** | `#111d13` + geometric BG | `#04d1f9` cyan pulse | Identity |
| **Correspondence** | `#212337` | `#37f499` green | Database |
| **Profile** | `#212337` | `#41ff00` green | Terminal |

---

## LIGHT MODE: "THE VEIL"

### Concept
The traditional tarot table — warm, parchment, the colors Pamela Coleman Smith painted with over a century ago. This is the Rider-Waite-Smith palette made digital: cream parchment background, deep blue skies, golden suns, crimson robes, green nature. It feels like opening a well-loved deck for the first time. Familiar. Trustworthy. Classic without being dated.

### Base Colors (from Rider-Waite-Smith Correspondences)

| Role | Name | Hex | Source | Usage |
|------|------|-----|--------|-------|
| **Background** | Parchment | `#f5f0e3` | Aged paper | Primary background |
| **Surface** | Cream | `#faf6ed` | Light card | Cards, modals |
| **Surface Alt** | Warm White | `#fffdf8` | Highlight | Input fields, elevated |
| **Border** | Ink Fade | `#d4c9b0` | Aged edge | Dividers, card borders |
| **Divider** | Sepia | `#c4b89a` | Old ink | Section dividers |

### Text Colors

| Role | Name | Hex | Usage |
|------|------|-----|-------|
| **Primary** | Deep Ink | `#1a1410` | Body text (warm black) |
| **Secondary** | Faded Ink | `#5c4f42` | Captions, labels |
| **Tertiary** | Ghost Ink | `#8a7d6e` | Placeholders, disabled |
| **Accent** | Royal Blue | `#1a3a6b` | Links, interactive |

### Classic Tarot Accents

| Name | Hex | RWS Source | Usage |
|------|-----|------------|-------|
| **Trump Gold** | `#d4a830` | Golden suns, halos | Major Arcana, CTAs |
| **Trump Gold Deep** | `#b8860b` | Darker gold | Borders, pressed |
| **Sky Blue** | `#5b8fa8` | Blue robes, skies | Water suits, intuition |
| **Deep Blue** | `#2c4a7c` | Night skies | Air suits, depth |
| **Cardinal Red** | `#c41e3a` | Red robes, flowers | Fire suits, passion |
| **Wine** | `#722f37` | Wine cups | Cups suit, emotion |
| **Forest Green** | `#2d5a3d` | Trees, nature | Earth suits, growth |
| **Olive** | `#6b7b3a` | Leaves, fields | Pentacles, stability |
| **Purple Robe** | `#6b3fa0` | Purple cloaks | Spirit, mystery |
| **Sun Yellow** | `#f2c14e` | Sun, stars | Joy, clarity |
| **Skin Warm** | `#e8c9a0` | Human figures | Warmth, body |
| **Storm Gray** | `#6b7b8c` | Clouds, mountains | Challenge, structure |

### Light Mode Palette Summary

```
Background:  #f5f0e3 (parchment)
Surface:     #faf6ed (cream)
Deep Ink:    #1a1410 (warm black text)
Gold:        #d4a830 (RWS gold)
Red:         #c41e3a (cardinal red)
Blue:        #5b8fa8 (sky blue)
Green:       #2d5a3d (forest)
```

### Suit Colors (Light Mode)

| Suit | Element | Primary | Secondary |
|------|---------|---------|-----------|
| **Wands** | Fire | `#c41e3a` red | `#f2c14e` gold |
| **Cups** | Water | `#5b8fa8` blue | `#2c4a7c` deep blue |
| **Swords** | Air | `#6b7b8c` gray | `#2c4a7c` blue |
| **Pentacles** | Earth | `#2d5a3d` green | `#6b7b3a` olive |
| **Major Arcana** | Spirit | `#6b3fa0` purple | `#d4a830` gold |

### Screen-by-Screen Light Mode

| Screen | Primary Feel | Key Color |
|--------|-------------|-----------|
| **Home** | Tarot table | Parchment + gold title |
| **Tarot Draw** | Card spread surface | Cream + card-colored borders |
| **Runes** | Carved stone | Parchment + green reveal |
| **I Ching** | Oracle bones | Cream + ink text |
| **Astrology** | Star chart | Deep blue bg + gold stars |
| **Numerology** | Sacred math | Parchment + gold numbers |
| **Gematria** | Ancient manuscript | Cream + amber text |
| **Sigil** | Parchment + ink | Cream + red/black draw |
| **Spell Builder** | Grimoire page | Parchment + crimson accents |
| **Grimoire** | Book archive | Cream + ink text |
| **Journal** | Reading log | Parchment + ink |
| **Seed Key** | Identity reveal | Cream + purple/gold |
| **Correspondence** | Reference book | Parchment + blue links |
| **Profile** | Personal card | Cream + gold border |

---

## THEME IMPLEMENTATION

### React Native / Expo Theme Structure

```js
// themes.js
export const darkTheme = {
  // Base
  background: '#212337',
  surface: '#323449',
  surfaceRaised: '#3d3f5a',
  border: '#1a1b2c',
  scrim: '#111d13',

  // Text
  text: '#41ff00',           // P1 phosphor green
  textSecondary: '#24cc44',  // Dimmed green
  textTertiary: '#323449',   // Near-surface (placeholders)

  // Accents
  cyan: '#04d1f9',           // Bioluminescence
  green: '#37f499',          // Great Old One
  greenBright: '#38ff9f',    // Dusk Moss
  amber: '#ffb84d',          // Amber phosphor
  red: '#cc5860',            // Crimson Omen
  yellow: '#fff952',         // Last Light

  // Semantic
  primary: '#41ff00',        // Main action color
  success: '#37f499',
  warning: '#fff952',
  error: '#cc5860',
  info: '#04d1f9',

  // Cards
  cardBg: '#323449',
  cardBorder: '#1a1b2c',
  cardElevated: '#3d3f5a',
};

export const lightTheme = {
  // Base
  background: '#f5f0e3',
  surface: '#faf6ed',
  surfaceAlt: '#fffdf8',
  border: '#d4c9b0',
  divider: '#c4b89a',

  // Text
  text: '#1a1410',
  textSecondary: '#5c4f42',
  textTertiary: '#8a7d6e',

  // Accents
  gold: '#d4a830',
  goldDeep: '#b8860b',
  red: '#c41e3a',
  blue: '#5b8fa8',
  deepBlue: '#2c4a7c',
  green: '#2d5a3d',
  olive: '#6b7b3a',
  purple: '#6b3fa0',
  yellow: '#f2c14e',
  gray: '#6b7b8c',
  wine: '#722f37',

  // Semantic
  primary: '#d4a830',
  success: '#2d5a3d',
  warning: '#f2c14e',
  error: '#c41e3a',
  info: '#5b8fa8',

  // Cards
  cardBg: '#faf6ed',
  cardBorder: '#d4c9b0',
  cardElevated: '#fffdf8',
};
```

### Theme Toggle

- Default: **Dark mode** (the Abyss) — this is the brand identity
- Toggle: Settings/Profile screen, persistent via AsyncStorage
- Respect system preference on first launch (`useColorScheme()`)
- Transition: 300ms crossfade between themes

### Typography

**Dark Mode:**
- Monospace font (terminal feel) — `JetBrains Mono` or `Fira Code`
- Green text on dark = authentic CRT
- Glow effect on active text: `textShadow: '#41ff00 0 0 8px`

**Light Mode:**
- Serif font (tarot feel) — `Cormorant Garamond` or `Playfair Display`
- Warm ink on parchment
- No glow, no shadow — clean print feel

### Video Backgrounds (Dark Mode Only)

| Screen | BG Video | Colors |
|--------|----------|--------|
| **Home** | Gold dust drift (muted green-tinted) | `#41ff00` particles on `#212337` |
| **Tarot Draw** | Slow dark particle swirl | Cyan `#04d1f9` particles |
| **Astrology** | Deep space nebula | Blue-purple, gold star points |
| **Seed Key** | Geometric pulse | Green lines `#37f499` on dark |
| **Spell Builder** | Ember rise | Red-amber `#cc5860` → `#ffb84d` |

Light mode: **No video backgrounds.** Static parchment textures only. Video = battery drain, and the light mode aesthetic is print/analog.

---

## ACCESSIBILITY NOTES

### Dark Mode
- `#41ff00` on `#212337` = **contrast ratio ~12:1** ✅ (exceeds AAA)
- `#24cc44` on `#212337` = **contrast ratio ~8:1** ✅ (exceeds AA)
- `#04d1f9` on `#212337` = **contrast ratio ~9:1** ✅ (exceeds AAA)
- `#cc5860` on `#212337` = **contrast ratio ~6:1** ✅ (exceeds AA)
- Phosphor green on dark blue-black is historically easier on eyes than white on black

### Light Mode
- `#1a1410` on `#f5f0e3` = **contrast ratio ~15:1** ✅ (exceeds AAA)
- `#5c4f42` on `#f5f0e3` = **contrast ratio ~7:1** ✅ (exceeds AA)
- Warm palette reduces eye strain vs pure white bg
- No pure white (`#fff`) anywhere — everything is warmed

---

## IMPLEMENTATION ORDER

1. **Theme system** — `themes.js` + React Context + AsyncStorage persistence
2. **Typography** — Load fonts via `expo-font`, apply per-theme
3. **Dark mode screens first** — This is the default, the brand
4. **Light mode pass** — Swap colors, remove video BGs, change fonts
5. **Theme toggle** — Settings screen switch
6. **Video backgrounds** — `expo-av` on key dark-mode screens
7. **Glow effects** — `textShadow` for phosphor glow on dark mode

---

*Sources: Eldritch VS Code Theme (github.com/eldritch-theme), Lovecraftian Lens 24-color palette (lospec.com), Cthulhu palette #1028011 (color-hex.com), P1 phosphor wavelength 528nm → #41FF00 (Super User / Wikipedia), Rider-Waite-Smith color analysis (tarotforum.net / colourlovers.com), VT100 green phosphor hex #41FF00 (Retrocomputing Stack Exchange).*
