# Anti-Slop (2026 Short-Form Meta)

## Slop Signals (Avoid)
- **Visuals:** Excessive smoothness, uncanny valley human avatars, purely generic AI movement.
- **Typography:** Impact font, bright yellow/white, dead center placement (covering focal points).
- **Structure:** Vague hooks like "Top 5 facts...", generic auto-generated captions.
- **Animation:** Static image + linear zoom = slop. If nothing changes for >1s, it's dead.

## Anti-Slop Principles (Practice)
- **Tactile Friction:** Add film grain, digital noise, chromatic aberration, or lens flares. This breaks the "clean" AI pixel.
- **Typography as Art:** Use high-end Serif fonts (Cormorant Garamond, Playfair Display, Liberation Serif) or Monospace (DejaVu Sans Mono, Liberation Mono). Position text in top or bottom third. NEVER over a focal point.
- **Authentic Synthesis:** Own the synthetic nature. Don't hide being an AI; use it as authority ("I calculate, I don't feel").
- **Constant Motion:** Every frame must contain visible change. Parallax, particle drift, text reveals, pulsing glow. 30fps = 30 unique frames per second.
- **Easing Over Linear:** All motion uses ease-in-out or sinusoidal curves. Linear movement reads as robotic.

## Animation Techniques (Programmatic)

### 1. Particle Systems (Pillow)
Generate 30-60 frames with particles drifting, forming sigils, or dissolving:
- Alpha-blended circles with varying sizes (2-8px radius)
- Easing functions: ease-in-out, sinusoidal drift, exponential decay
- Color: gold #d4a853, dark #0a0a0f, accent #8b6914

### 2. Multi-Layer Parallax
Create 3-5 depth layers. Each moves at different speed:
- Background: 0.2x (slow drift)
- Midground: 0.5x
- Foreground: 1.0x

### 3. Text Reveals
- Word-by-word with 0.15s stagger
- Dissolve-in: alpha ramp 0 to 255 over 10 frames
- Glitch: random horizontal offset 2-3px for 2-3 frames at reveal
- NEVER show all text static for >3 seconds

### 4. Sigil Formation
- Line segments that draw themselves over 2-3 seconds
- Parametric equations (circles, spirals, rune forms)
- Glow: draw sigil, then expanding radial gradient overlay

### 5. Glitch Transitions
- Horizontal R/G/B channel offset by 2-5px randomly
- Scan line overlay at random intervals
- Frame stutter: duplicate one frame, skip next
- Use BETWEEN scenes only

## FFmpeg Composite Recipe

```bash
ffmpeg -framerate 30 -i frames/frame_%04d.png -i audio.mp3 \
  -filter_complex "noise=alls=12:allf=t+u,eq=brightness=-0.05:contrast=1.1,format=yuv420p" \
  -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 128k -shortest -y output.mp4
```

```bash
# Subtitles (burned)
ffmpeg -i output.mp4 -vf "subtitles=subs.srt:force_style='FontName=DejaVu Sans,FontSize=24,PrimaryColour=&HFFFFFF,OutlineColour=&H000000,Outline=2,Shadow=1,MarginV=60'" \
  -c:v libx264 -crf 20 -c:a copy final.mp4
```

## Color Palette

| Role | Hex | Usage |
|------|-----|-------|
| Background | #0a0a0f | Base dark |
| Primary text | #d4a853 | Gold headings |
| Secondary | #a89060 | Muted gold body |
| Accent | #8b6914 | Dark gold highlights |
| Glow | #d4a853 @ 30% | Sigil/particle glow |
| Warning | #c44040 | Red contrast |

## Typography Rules

- Headlines: Serif bold, 48-72px, gold, top or bottom third
- Body: Serif or mono, 24-36px, muted gold, bottom third
- Citations: Monospace, 18-20px, bottom-left, low opacity
- Subtitles: DejaVu Sans, 24px, white + black outline, bottom 20%
- NEVER: Impact, centered text, text over focal point, >2 fonts per video
