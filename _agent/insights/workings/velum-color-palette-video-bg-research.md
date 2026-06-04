# Velum App — Color Palette & Video Background Research

**Date:** 2026-06-04
**Purpose:** Design system foundations for Velum app UI
**Target:** 16-34 UK/US, spiritually curious + tech-literate, anti-vague-WitchTok

---

## 1. COLOR PALETTE DIRECTIONS

### Direction A: "Gilded Omen" (Recommended Primary)
*Inspired by: Golden Dawn King Scale + premium tarot deck packaging*

| Role | Color | Hex | Usage |
|------|-------|-----|-------|
| **Background** | Deep Navy Black | `#0a0f1a` | Primary background |
| **Surface** | Dark Charcoal | `#141924` | Cards, modals, surfaces |
| **Surface Raised** | Slate | `#1e2536` | Elevated cards, headers |
| **Primary Gold** | Antique Gold | `#c6a44a` | Accents, CTAs, active states |
| **Gold Light** | Champagne | `#f4e7c4` | Headings, highlights |
| **Gold Dark** | Burnished | `#8b6914` | Shadows, pressed states |
| **Text Primary** | Ivory | `#f2ede3` | Body text |
| **Text Secondary** | Muted Silver | `#8d99ae` | Captions, labels |
| **Accent Warm** | Deep Crimson | `#7f2a3b` | Danger, fire suits, The Tower |
| **Accent Cool** | Indigo | `#2d5aa6` | Water suits, intuition, The Moon |
| **Accent Earth** | Sage | `#6b8f71` | Earth suits, growth, Pentacles |
| **Rare/Special** | Amethyst | `#6a4c7a` | Premium features, Arcane Key |

**Why this works:** The navy-black base avoids pure black (which feels cheap on OLED). Antique gold reads as luxurious without being brassy. The three accent colors map to elemental suits (fire/wands, water/cups, earth/pentacles) with indigo for air/swords.

---

### Direction B: "Obsidian Ink"
*Inspired by: Modern tarot booking UIs + high-contrast dark mode*

| Role | Color | Hex | Usage |
|------|-------|-----|-------|
| **Background** | True Black | `#0b0b0d` | Primary background |
| **Surface** | Dark Slate | `#1a1d2e` | Cards, surfaces |
| **Primary Gold** | Bright Gold | `#efbf04` | Accents, CTAs |
| **Gold Muted | Brass | `#b8860b` | Secondary accents |
| **Text Primary** | White | `#edf2f4` | Body text |
| **Text Secondary** | Cool Gray | `#8d99ae` | Captions |
| **Accent** | Signal Red | `#b23a48` | Alerts, important |

**Why this works:** Maximum contrast. Very modern, very clean. Used by apps like "Mystify" and "Santana". Risk: can feel too "fintech" if not warmed up with textures.

---

### Direction C: "Velvet Nightfall"
*Inspired by: Mystic event posters + nocturnal aesthetics*

| Role | Color | Hex | Usage |
|------|-------|-----|-------|
| **Background** | Deep Purple-Black | `#0e0b14` | Primary background |
| **Surface** | Dark Plum | `#2a1f3d` | Cards, surfaces |
| **Primary Gold** | Rose Gold | `#b76e79` | Accents (unusual) |
| **Gold Alt** | Warm Gold | `#d4a853` | Secondary accents |
| **Text Primary** | Lavender White | `#e8e1f2` | Body text |
| **Text Secondary** | Dusty Lavender | `#b8a7d9` | Captions |
| **Accent** | Electric Violet | `#4a3f8f` | Highlights |

**Why this works:** The purple base is distinctive — no major tarot app uses it. Rose gold is unexpected. Risk: may read as "feminine" in a way that narrows the audience.

---

### Direction D: "Smoky Amethyst"
*Inspired by: Card back patterns + enigmatic aesthetics*

| Role | Color | Hex | Usage |
|------|-------|-----|-------|
| **Background** | Charcoal Purple | `#3a2f3f` | Primary background (lighter) |
| **Surface** | Deep Amethyst | `#6a4c7a` | Cards, surfaces |
| **Primary Gold** | Pale Gold | `#d7cde5` | Text, accents |
| **Gold Bright** | Bright Amethyst | `#9c86b3` | Active states |
| **Text Primary** | Off-White | `#f2ede3` | Body text |
| **Text Secondary** | Muted Purple | `#9c86b3` | Captions |

**Why this works:** Lighter than the others — easier to read, less oppressive. The amethyst base is mystical without being dark-and-edgy. Risk: less dramatic, may not stand out in app store screenshots.

---

### Golden Dawn Color Correspondences (Reference)

The Golden Dawn assigned specific colors to each Sephirah and Path. These can inform feature-specific accent colors:

| Sephirah | Element | Color (King Scale) | Hex Approx | Tarot Suit |
|----------|---------|-------------------|------------|------------|
| Kether | Pure White | White brilliance | `#f5f5f5` | — |
| Chokmah | Blue | Pure soft blue | `#7ba7cc` | Swords/Air |
| Binah | Crimson | Black (hidden red) | `#1a0505` | — |
| Chesed | Deep Violet | Blue | `#3a3f8f` | Wands/Fire |
| Geburah | Orange | Scarlet red | `#cc2936` | — |
| Tiphareth | Clear Rose Pink | Yellow (gold) | `#f2c14e` | — |
| Netzach | Amber | Emerald green | `#4a8f5a` | Pentacles/Earth |
| Hod | Violet Purple | Orange | `#cc6633` | Cups/Water |
| Yesod | Indigo | Violet | `#6a4c7a` | — |
| Malkuth | Yellow | Citrine/Olive/Russet/Black | Multi | — |

**Application:** Use these for suit-specific card borders, reading accent colors, and elemental associations throughout the app.

---

### Competitor Color Analysis

| App | Base | Accent | Notes |
|-----|------|--------|-------|
| **Co-Star** | Deep purple-black | White + pastel gradients | Very clean, very minimal. No gold. |
| **The Pattern** | Dark navy | White + blue accents | Feels clinical, not mystical. |
| **Sanctuary** | Black | Gold + white | Closest to our direction. Uses gold well. |
| **Mystify** | True black | Bright gold + red | High contrast, aggressive. |
| **Golden Thread** | Warm dark brown | Gold + cream | Feels vintage, less modern. |
| **Velum (current)** | `#1a1a2e` | `#ffd700` | Too saturated, reads "game UI". |

**Gap:** No competitor uses the navy-black + antique gold + elemental accent system. Most go pure black + bright gold (cheap) or warm brown (dated). Direction A owns the space between.

---

## 2. VIDEO BACKGROUND DIRECTIONS

### What Works for Dark Mystical Apps

**Key requirements:**
- Seamless loop (no visible start/end)
- Dark base (must not compete with UI elements)
- Subtle motion (background, not foreground)
- Gold/white particles or light effects
- 4K resolution, small file size (<10MB for mobile)
- No sound

---

### Direction A: "Gold Dust Drift" (Recommended)
*Floating gold particles on black, slow drift*

**Source options:**
- **Pixabay** (free, CC0): Search "golden particles black background loop" — 4,600+ results
  - Best: `pixabay.com/videos/search/golden%20particle` — several 4K seamless loops
- **Vecteezy** (free with attribution): `vecteezy.com/free-videos/gold-loop` — 13,000+ results
- **YouTube** (free, check license): `youtube.com/watch?v=7PSyFupM4JU` — "Golden Particles Shiny Loop Seamless 4k"

**Spec:**
- 15-30 second loop
- Gold particles: `#c6a44a` to `#f4e7c4` range
- Particle size: 2-8px
- Drift speed: very slow (0.5-1px per frame)
- Density: sparse (20-40 particles visible at once)
- Background: pure black or very dark navy

**Usage:** Home screen background, loading screens, card draw reveal background.

---

### Direction B: "Nebula Pulse"
*Slow-moving nebula/cloud effect in dark blue-purple*

**Source options:**
- **Shutterstock** (paid): `shutterstock.com/video/search/dark-nebula-loop`
- **Adobe Stock** (paid): `stock.adobe.com/search/video?k=dark+nebula+loop`
- **Free alternative:** Generate with TouchDesigner or After Effects

**Spec:**
- 30-60 second loop
- Colors: deep blue `#0b1b3d`, purple `#2a1f3d`, hints of gold
- Very slow morphing/breathing motion
- Subtle star-like bright points

**Usage:** Astrology screen background, meditation/breathing timer.

---

### Direction C: "Ink Diffusion"
*Black ink dropping into dark water, slow bloom*

**Source options:**
- Search "ink drop loop black background" on Pixabay/Videezy
- Multiple free 4K options available

**Spec:**
- 10-20 second loop
- Black ink on dark surface
- Very slow bloom and fade
- Minimal, elegant

**Usage:** Sigil builder background, spell casting animation.

---

### Direction D: "Geometric Glow"
*Subtle geometric lines/patterns glowing gold on dark*

**Source options:**
- Search "geometric line animation loop dark gold"
- Sacred geometry patterns (Flower of Life, Metatron's Cube)

**Spec:**
- 20-30 second loop
- Thin gold lines `#c6a44a` at low opacity (20-40%)
- Slow rotation or pulse
- Geometric patterns: triangles, hexagons, circles

**Usage:** Seed key generation, correspondence oracle, grimoire.

---

### Direction E: "Ember Rise"
*Small ember/fire particles rising from bottom*

**Source options:**
- Search "ember particles loop black background"
- Pixabay has several free options

**Spec:**
- 15-20 second loop
- Warm orange-red-gold particles
- Rise from bottom, fade at top
- Very sparse (10-20 embers)

**Usage:** Fire suit readings, spell builder, servitor creation.

---

## 3. IMPLEMENTATION NOTES

### For React Native / Expo

**Video backgrounds:**
- Use `expo-av` `<Video>` component
- Set `shouldPlay={true}` `isLooping={true}` `isMuted={true}` `resizeMode="cover"`
- Place behind content with `position: 'absolute'` and `zIndex: -1`
- **Performance:** Use compressed MP4 (H.264), 720p is sufficient for background
- **Fallback:** Static gradient for low-battery mode or if video fails to load

**Color tokens (to define in theme):**
```js
colors: {
  background: '#0a0f1a',
  surface: '#141924',
  surfaceRaised: '#1e2536',
  gold: '#c6a44a',
  goldLight: '#f4e7c4',
  goldDark: '#8b6914',
  text: '#f2ede3',
  textMuted: '#8d99ae',
  accentFire: '#7f2a3b',
  accentWater: '#2d5aa6',
  accentEarth: '#6b8f71',
  accentAir: '#6a4c7a',
}
```

### Recommended Combinations by Screen

| Screen | Palette | Video BG |
|--------|---------|----------|
| **Home** | Direction A | Gold Dust Drift |
| **Tarot Draw** | Direction A + elemental accents | Gold Dust Drift (during reveal) |
| **Astrology** | Direction A + planetary colors | Nebula Pulse |
| **Runes** | Direction A + earth tones | Ember Rise |
| **I Ching** | Direction A + yin-yang balance | Ink Diffusion |
| **Sigil Builder** | Direction A + geometric accents | Geometric Glow |
| **Spell Builder** | Direction A + fire accent | Ember Rise |
| **Grimoire** | Direction A | Static (text-heavy) |
| **Journal** | Direction A | Static (text-heavy) |
| **Seed Key** | Direction A + amethyst | Geometric Glow |
| **Correspondence** | Direction A + elemental | Nebula Pulse |
| **Profile** | Direction A | Gold Dust Drift |

---

## 4. NEXT STEPS

1. **Brandon picks palette direction** (A/B/C/D) — I recommend A
2. **Brandon picks video BG direction** (A/B/C/D/E) — I recommend A for home, B for astrology
3. **Source actual video files** — download from Pixabay (free) or purchase from Shutterstock
4. **Implement theme system** in the app with chosen colors
5. **Add video backgrounds** to key screens using expo-av

---

*Sources: Media.io tarot color palettes, Dribbble Nixtio astrology app, Golden Dawn color scales (Luminous Tree / echtrai.org), Pixabay/Vecteezy/Shutterstock video libraries, competitor app analysis.*
