# FFmpeg + Pillow Programmatic Video Pipeline

## Reference implementation for generating TikTok/Reels/Shorts videos without GPU or API keys.
## This is the actual working pattern from the Velum project.

## Script Format (what gets fed to the pipeline)

Each video is defined as a list of "beats" — timed text reveals with associated visual:

```python
beats = [
    (0.12, 0.26, "LINE OF TEXT", font_size, (R,G,B), y_position),
    (0.26, 0.40, "NEXT LINE",   font_size, (R,G,B), y_position),
    # (start_t, end_t, text, size, color, y_pos)
]
```

## Rendering Loop (per-frame)

```python
for frame_idx in range(TOTAL_FRAMES):
    t = frame_idx / TOTAL_FRAMES  # normalized 0-1

    img = bg.copy()              # Start with pre-rendered background
    draw = ImageDraw.Draw(img)

    # 1. Particles (animated ellipses drifting upward)
    for p in particles:
        x = p['x'] + p['vx']*idx*0.6 + sin(idx*0.12+p['ph'])*12
        y = p['y'] + p['vy']*idx*0.6
        r = max(0.3, p['r'] * (0.6+0.4*abs(sin(idx*0.09+p['ph']))))
        draw.ellipse([x-r, y-r, x+r, y+r], fill=color)

    # 2. Sigil (geometric, rotating, glowing)
    for layer in (2, 1, 0):
        pts = [(cx + r*cos(rot + 2pi*i/n), cy + r*sin(rot + 2pi*i/n)) for i in range(n)]
        draw.line([pts[i], pts[(i+2)%n]], fill=color, width=max(1, 3-layer))

    # 3. Text (timed reveals with slide+fade)
    for start, end, text, sz, color, ty in beats:
        p = (t-start)/(end-start)
        slide = int((1-ease_out(p))*20)
        draw.text((tx, ty+slide), text, font=font, fill=lerp_c(BG, color, ease_out(p)))

    # 4. Glitch bars at beat transitions
    # 5. Film grain (sparse, blended at 6-7%)
    # 6. Vignette (radial gradient mask)
    # 7. Brand watermark

    frame.save(f"frames/f_{frame_idx:05d}.png")
```

## FFmpeg Encoding

```bash
ffmpeg -framerate 30 -i frames/f_%05d.png \
    -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
    -t 12 video.mp4
```

With audio mix:
```bash
ffmpeg -i video.mp4 -i narration.wav \
    -c:v copy -c:a aac -b:a 128k -shortest final.mp4
```

## TTS Narration

Edge TTS (built-in to Hermes):
```python
text_to_speech(text="Your script here", output_path="narration.ogg")
```

## Performance Benchmarks

| Frame count | Time (1080×1920) | Notes |
|-------------|-------------------|-------|
| 360 (12s)   | ~90 seconds       | 100 particles, 5 text beats, nebula bg |
| 1800 (60s)  | ~8 minutes        | Same complexity |
| 360         | >10 minutes       | IF using per-pixel background rendering |

Key: pre-render background ONCE, use Image.copy() per frame. Never do per-pixel math in the frame loop.

## Dependencies

- Python 3 with Pillow (pip install Pillow)
- ffmpeg (system package)
- TTS via Hermes built-in text_to_speech
- Fonts: DejaVu Serif Bold, DejaVu Sans Mono Bold (system fonts)
