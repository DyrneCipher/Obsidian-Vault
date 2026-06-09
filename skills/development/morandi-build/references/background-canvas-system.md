# BackgroundCanvas — Latent Cathedral Shader System

## What It Is
A canvas 2D background animation system with 6 context-aware presets. Zero dependencies, ~12KB to bundle, 60fps.

## Architecture
- Single `<canvas>` element, fixed position, z-index 0
- App content wrapped in `z-index: 1` div above it
- `requestAnimationFrame` render loop
- Particle system (dots, lines, rings, glyphs)
- Geometry nodes (shapes per preset style) with connection lines
- Crossfade transitions between presets (1.2s default)

## Presets

| Preset | Screen(s) | Movement | Geometry Style | Gold Intensity |
|---|---|---|---|---|
| onboarding | Handshake/profile | Drift | Cathedral arches | 0.7 |
| dashboard | Dashboard/chat | Breathing | Data grid fragments | 0.5 |
| tarot | Tarot menu/spreads | Orbiting | Card outlines | 0.8 |
| reading_table | Reading table | Settling | Cathedral + glow | 0.6 |
| chart | Chart/oracle | Orbiting | Zodiac rings | 0.6 |
| grimoire | Grimoire/journal/log | Falling | Parchment ornaments | 0.45 |
| toolbox | Toolbox menu | Flow | Crystalline | 0.5 |

## Geometry Styles
- `crystalline` — Hexagonal crystals with inner cross
- `cathedral` — Gothic arch shapes with vertical line
- `orbital` — Ring with orbiting dot
- `grid` — Data grid fragment (checkerboard)
- `parchment` — Aged corner ornaments with cross
- `zodiac` — Zodiac ring segments with planet dot
- `cards` — Card outline with inner triangle

## Movement Styles
- `drift` — Linear particle drift
- `orbit` — Particles orbit center, geometry orbits targets
- `flow` — Horizontal flow with sine vertical
- `breathe` — Gentle pulsing from target positions
- `settle` — Slow descent with damping
- `fall` — Downward with sine horizontal
- `pulse` — Speed modulated by sine wave

## Key Files
- `src/components/BackgroundCanvas.tsx` — Full component (~500 lines)
- `src/App.tsx` — Integration: `<BackgroundCanvas screen={screen} />` + z-index wrapper div
- `src/styles.css` — `body::before` disabled (replaced by canvas)

## Integration Pattern
```tsx
// In App.tsx return:
return <main className="app">
  <BackgroundCanvas screen={screen} transitionDuration={1200} />
  <div style={{ position: 'relative', zIndex: 1 }}>
    {/* all screen content */}
  </div>
</main>
```

## Design Decision: Canvas vs Video
Canvas chosen over video because:
- Zero bandwidth (no file downloads)
- Instant load
- Reactive to screen transitions
- No codec/format issues
- Bundle cost: ~12KB vs 500KB+ per video

Future upgrade path: AI-generated video assets (Sora/Runway/Veo) as `<video>` elements for higher fidelity. Canvas is the "always works" baseline.

## Market Research Basis
- 82% of mobile users prefer dark mode (OLED battery savings: 47%)
- Nobody in tarot/spatial space uses ambient background motion — whitespace opportunity
- 2026 trends: glassmorphism, liquid glass, micro-motion as feedback
- Target audience (16-34, tech-literate, anti-vague-WitchTok) expects atmospheric depth from AI apps
- "Latent Cathedral" chosen over: Void/Nebula (generic), Living Ink (chaotic), Data Mysticism (too niche), Elemental (WitchTok cliché)
