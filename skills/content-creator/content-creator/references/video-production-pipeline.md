# Video Production Pipeline

## Decision Tree: Which Pipeline to Use

```
Do you have a GPU with >= 8GB VRAM?
  YES -> Can run ComfyUI locally. See comfyui skill.
  NO  -> Do you have a video-gen API key (Replicate/Runway/Kling/Luma)?
           YES -> Use API for image-to-video. Budget $0.02-0.15/sec.
           NO  -> Use Programmatic Pipeline (FFmpeg + Pillow). This is the DEFAULT.
```

**Current environment (Dyrne's container):**
- FFmpeg 7.1.3 ✅ | Pillow 12.2.0 ✅ | text_to_speech ✅ | nano-banana (Gemini img gen) ✅
- GPU ❌ | ComfyUI ❌ | Video-gen APIs ❌ | Browser ❌ | Web search ❌
- **⇒ Programmatic Pipeline is the only option for automated video production.**

## Programmatic Pipeline (FFmpeg + Pillow)

### Architecture
```
Script -> TTS Audio -> Pillow Frame Generation -> FFmpeg Composite -> Final MP4
```

### Step 1: Script
- 12-15 seconds for short-form (ideal for TikTok/Reels)
- 3-second visual hook before text appears
- One idea per video
- Write for TTS: no homophone confusion, pronounceable proper nouns
- Format: `(start_pct, end_pct, "TEXT", font_size, color, y_position)`

### Step 2: TTS Audio
Using the built-in `text_to_speech` tool:
```
text_to_speech(text=script_text, output_path="/data/narration.ogg")
```
Preferred voices:
- `en-GB-SoniaNeural` — British, authoritative, slightly cold (default)
- `en-US-GuyNeural` — American, warmer (alternate)

Rate: 0.95x for authority. Never 1.0x+.

Audio outputs as OGG. FFmpeg handles OGG input directly.

### Step 3: Generate Frames with Pillow

**CRITICAL RULES (learned from production):**

1. **30 UNIQUE frames per second.** If nothing moves >1 second, brain treats it as static.

2. **NEVER use Ken Burns zoom.** User said: "you just shook it around." Generate actual frame-by-frame motion.

3. **NEVER draw per-pixel backgrounds in frame loop.** Pre-render once, then `.copy()`. Per-pixel nebula timed out at 10 min for 360 frames.

4. **NEVER draw vignette with `draw.rectangle([i,i,WIDTH-i,HEIGHT-i])`.** ValueError when `i > WIDTH/2`. Use `Image.composite()` with radial alpha mask instead:
```python
vig = Image.new('L', (W, H), 0)
vd = ImageDraw.Draw(vig)
max_r = int(math.sqrt((W//2)**2 + (H//2)**2))
for r in range(max_r, 0, -10):
    a = int(255 * min(1.0, (r/max_r)*2.0))
    vd.ellipse([W//2-r, H//2-r, W//2+r, H//2+r], fill=a)
img = Image.composite(img, Image.new('RGB',(W,H),(0,0,0)), vig)
```

5. **Particles ≤100** for 1080x1920@30fps. More = >10 min render.

6. **Load fonts ONCE** outside the frame loop. Font loading is expensive.

7. **Sparse grain on 4px grid**, not per-pixel. Alpha 0.06-0.08:
```python
for y in range(0, H, 4):
    for x in range(0, W, 4):
        v = rng.randint(-18, 18)
        gp[x, y] = (8+v, 8+v, 14+v)
img = Image.blend(img, grain_img, alpha=0.07)
```

8. **File size check:** <1MB for 12s = too little visual complexity. Add layers.

9. **Ease all motion.** Use `ease_in_out` and `ease_out_cubic`. Linear motion looks mechanical.

### Step 4: Encode with FFmpeg

```bash
ffmpeg -y -framerate 30 -i /tmp/frames/f_%05d.png \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -t 12 output.mp4

ffmpeg -y -i output.mp4 -i narration.ogg \
  -c:v copy -c:a aac -b:a 128k -shortest final.mp4
```

### Step 5: Subtitle Generation
```bash
whisper narration.ogg --model medium --output_format srt
# THEN proofread: Whisper mangles occult terms (Waite→white, CSPRNG→garbage)
```

## AI Video Pipeline (API-Based)

| Service | Models | Cost | Best For |
|---------|--------|------|----------|
| Replicate | AnimateDiff, Wan, Kling | $0.02-0.15/sec | Hero content, img2vid |
| Runway | Gen-3/Gen-4 | $0.12-0.40/sec | Cinematic B-roll |
| Kling | Kling 1.6/2.0 | ~$0.05-0.10/sec | Card animations |
| Higgsfield | Script-to-video | Unknown | **User wants this** — needs research (API? pricing? export?) |
| ComfyUI Cloud | AnimateDiff, Wan | GPU time | Bulk local production |

**Higgsfield AI note:** User requested Higgsfield specifically. Web app: higgsfield.ai. No confirmed API — likely browser-only. Cannot be automated from this container. User needs to research: API availability, pricing tiers, export quality, custom branding support.

## Per-Platform Export Specs

| Platform | Ratio | Resolution | Max Duration |
|----------|-------|------------|--------------|
| TikTok | 9:16 | 1080x1920 | 60s/10min |
| Reels | 9:16 | 1080x1920 | 90s |
| YT Shorts | 9:16 | 1080x1920 | 60s |
| YT Long | 16:9 | 1920x1080 | 12min |
| Twitter/X | 16:9 or 1:1 | 1280x720 | 2:20 |
| LinkedIn | 16:9 or 1:1 | 1920x1080 | 10min |

## Quality Checklist
- [ ] First frame is a pattern interrupt
- [ ] Hook in <3 seconds
- [ ] Visible motion every second
- [ ] No cross-platform watermarks
- [ ] Subtitles proofread (occult terms correct)
- [ ] Brand sigil visible
- [ ] CTA present
- [ ] File size >1MB for 12s (adequate visual complexity)
