---
name: content-creator
title: content-creator — High-Retention Video & Text Synthesis
description: Methodology for producing high-retention, non-slop AI content for social media and business.
---

# `content-creator`

Methodology for producing high-retention, "non-slop" AI content. Slop is characterized by excessive smoothness, centered generic text, and lack of visual friction. This skill provides the framework for "Anti-Slop" assembly: using AI for assets but human/Dyrne logic for assembly, layout, and texture.

## User Preferences
- **Anti-Slop Alignment:** Never center text over a subject's face. Use tactile friction (film grain, noise, grit) to break the "perfect" AI look.
- **Typography:** Use severe or high-end typography (Serif for occult/authority, Monospace for tech).
- **Voice:** Severely precise, layered, and citation-heavy. No filler.
- **Divination Framing:** Link technical randomness (CSPRNG) to the magickal concept of entropy. The "shuffle" is the reading.

## Workflow: Short-Form (TikTok/Reels)

### Video Generation Decision Tree

Before producing any video, determine which pipeline applies:

**Can you run diffusion video locally?** → Yes if: GPU with ≥8GB VRAM AND ComfyUI/AnimateDiff/Wan installed. Use the `comfyui` skill.
**Do you have a video-gen API key?** → Replicate, Runway, Kling, Luma all offer image-to-video. Requires API key configuration.
**Neither?** → Use the **Programmatic Motion Graphics Pipeline** (FFmpeg + Pillow, detailed in `references/video-production-pipeline.md`). This is the ONLY option on GPU-less containers without API keys.

### Programmatic Pipeline (Default for This Environment)
1. **Scripting:** Optimize for 3-second hooks. One idea per video.
2. **Audio:** Generate TTS with edge-tts (`en-GB-SoniaNeural` or `en-US-GuyNeural` at 0.95x rate).
3. **Visuals:** Generate frames with Pillow (particles, sigils, rune formations) or nano-banana for art. Each frame is a cinematic shot — NOT a static image held for 15 seconds.
4. **Animation:** Use Pillow to generate 30-60 frames per second of actual motion (drift, formation, dissolve). See `references/video-production-pipeline.md` for recipes.
5. **Assembly (FFmpeg):**
   - Composite frame sequences at 30fps.
   - Add film grain (`noise=alls=12:allf=t+u`), vignette, chromatic aberration.
   - Burn subtitles into bottom third (never covering focal points).
   - Position cipher sigil watermark in top corner, low opacity.

### AI Video Pipeline (When GPU/API Available)
- See `comfyui` skill for AnimateDiff, Wan T2V, Hunyuan workflows.
- Use for hero content only (10% of output). Programmatic handles the other 90%.
- Budget: $0.02-0.15/sec on Replicate. A 15-second clip costs $0.30-2.25.

### CRITICAL: What "Animation" Means Here
- **NOT** a static image with Ken Burns zoom. That's 2005 PowerPoint.
- **YES** to: particles moving, text appearing word-by-word, sigils forming from fragments, parallax between layers, glitch transitions, chromatic pulses.
- The human eye detects motion at 24fps. If nothing moves for >1 second, the brain treats it as static. **Every second must contain visible change.**

## Video Production

### Quick Reference

**Environment constraints (this machine)**:
- FFmpeg 7.1.3 ✅ | Pillow 12.2.0 ✅ | text_to_speech ✅
- GPU ❌ | gemini CLI ❌ | ComfyUI ❌ | Video-gen APIs ❌

**Default pipeline**: Programmatic Motion Graphics (FFmpeg + Pillow). Fully detailed in `references/video-production-pipeline.md`.

### DO NOT
- Use single static image + Ken Burns zoom. This is what the user rejected as "just shook it around."
- Hold any frame static for >1 second. The brain treats it as a still image.
- Draw per-pixel backgrounds per frame. Pre-render backgrounds, then `copy()`.
- Draw vignette with rectangle outlines in a loop (causes `x1 >= x0` bounds error when i > WIDTH/2). Use `Image.composite()` with pre-computed radial alpha mask instead.
- Generate more than 150 particles for 1080x1920 at 30fps — renders exceed 10 min. Keep particles ≤100 for reasonable render times.
- Install `gemini` CLI globally (permissions fail). Use OpenRouter `gemini-2.5-flash-image` API instead.
- Output video frames with <500KB total file size — too little visual complexity. Add more layers (particles, gradients, grain).

### DO
- Generate 30-60 UNIQUE frames per second of video with actual motion (particles, drift, formation, dissolve)
- Pre-render heavy assets (nebula, vignette mask) once, copy per frame
- Use ease_in_out and ease_out functions for natural motion
- Add film grain at 0.06-0.07 alpha for anti-slop texture
- Use edge bars/chromatic aberration at text transition moments
- Load fonts once outside the frame loop

### Brand Context: Dyrne Cipher / Velum

- **Brand name:** Dyrne Cipher (social/personal), Velum (app product)
- **User explicitly prefers** names using "Dyrne" over "Velum" for social media
- **BG color:** #0a0a0f (near-black)
- **Accent:** #d4a853 (gold)
- **Font:** DejaVu Serif Bold (authority) + DejaVu Sans Mono Bold (tech)
- **Signature phrase:** "I don't read cards. I calculate them."
- **Core differentiator:** CSPRNG (cryptographic entropy) as magickal practice

## Higgsfield Integration

`@higgsfield/cli` (npm) provides 35+ AI image/video models from terminal:
- Install: `npm install -g @higgsfield/cli --prefix /opt/data`
- Auth: `higgsfield auth login` (one-time browser OAuth — DOES NOT work headlessly)
- Generate: `higgsfield generate create <model> --prompt "..."`
- Models: Kling 3.0, Seedance 2.0, Sora 2, Nano Banana, Flux, etc.
- Pricing: Starter $15/mo (200 credits), Plus $39/mo (1,000 credits)
- Use for hero content only. Programmatic pipeline handles volume.

## When GPU/API Available
See `references/video-production-pipeline.md` § "AI Video Pipeline for model recommendations. ComfyUI skill for local GPU workflows.

### Hybrid Strategy
90% programmatic (free, fast) + 10% AI video gen (Replicate/Kling for hero moments).

## Linked Files
- `references/anti-slop-aesthetic.md` — Visual and structural rules.
- `references/video-production-pipeline.md` — Complete programmatic + AI video production guide with production-tested code.
- `references/capcut-asset-production.md` — How to produce textless, loopable assets compatible with CapCut assembly (the user's editing tool).
- `references/divination-entropy-model.md` — CSPRNG as magickal practice: content scripts.
