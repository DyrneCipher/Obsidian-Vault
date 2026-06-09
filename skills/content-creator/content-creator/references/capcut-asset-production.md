# CapCut Asset Production Guide

## What Is CapCut?

CapCut is ByteDance's (TikTok's parent company) free video editor. It's the #1 editing app for TikTok/Reels creators. Available as desktop app, mobile app, and web editor.

## Key CapCut Features for Our Workflow

### Auto-Captions
- Speech-to-text from any audio (~95% accuracy for clear English)
- Styles: typewriter, bounce, pop, karaoke highlight, neon glow
- **Always burn captions** — 85% of TikTok watches without sound
- Export as SRT or burn in

### Text-to-Speech
- Built-in TTS with multiple voices
- We generate our own TTS (higher quality) and import as audio tracks

### Templates
- Thousands of pre-made templates by trend/vibe
- Auto-import footage into templates (auto-edits to beat)
- Trending templates get distribution boost from TikTok algorithm

### Effects Library
- **Visual:** Glitch, VHS, chromatic aberration, shake, zoom punch, light leaks, ink splatter, smoke, fire, particle effects, film grain
- **Transitions:** Glitch, ink wipe, zoom spin, morph, flash, swipe
- **AI:** Background removal, auto-reframe (16:9→9:16), color correction, thumbnail generation

### Audio Features
- Auto-sync clips to music beat
- Sound effects library (whooshes, impacts, ambience)
- Auto-ducking (music drops when voice speaks)
- Trending sounds library (same as TikTok)

## Hybrid Pipeline: Our Assets → CapCut Assembly

### What We Produce (Automated)
1. **Background loops** — 5-10s seamless loops (nebula, particles, sigils). No text. Just atmosphere.
2. **Card reveal animations** — Tarot cards appearing/flipping. No text.
3. **Transition clips** — Glitch, ink wipe, particle bursts as standalone clips.
4. **TTS audio tracks** — Narration as separate WAV files, synced to timestamps.

### What User Does in CapCut
1. Import background loop
2. Drop in card reveals / transition clips
3. Apply CapCut text templates + auto-captions
4. Add trending music/sounds from CapCut library
5. Export and post

### File Naming Convention
```
velum_bg_nebula_01.mp4      (loopable background)
velum_bg_sigil_01.mp4       (loopable sigil animation)
velum_card_fool_reveal.mp4  (card flip animation)
velum_transition_glitch.mp4 (transition clip)
velum_tts_line01.wav        (narration audio)
velum_tts_line02.wav        (narration audio)
```

### Export Specs for CapCut Import
- MP4 (H.264)
- 1080x1920 (9:16 vertical)
- 30fps
- No watermarks
- No burnt-in text

## Higgsfield AI (User Request)

User wants to use Higgsfield AI for script-to-video. Key facts:
- Web app: higgsfield.ai
- Script-to-video: paste text → AI generates video with B-roll, voiceover, captions
- AI avatars, style transfer, direct publishing
- **No confirmed API** — likely browser-only interface
- Cannot be automated from this container without API access

### Research Needed from User
1. Does Higgsfield have an API?
2. What are the pricing tiers?
3. Can you upload custom images as B-roll?
4. What export quality? (1080p? Watermark on free tier?)
5. Can you use custom TTS audio instead of their built-in?

### Comparison: Higgsfield vs Our Pipeline
| Feature | Higgsfield | Our Pipeline |
|---------|-----------|--------------|
| Script-to-video | ✅ One-click | ⚠️ Semi-auto |
| Custom occult art | ❌ Generic stock | ✅ Fully custom |
| Brand consistency | ⚠️ Style transfer | ✅ Pixel-perfect |
| Batch production | ❌ One-at-a-time | ✅ 12+ per batch |
| Cost | ~$20-50/mo | Free (compute) |
| Automation | ❌ Browser only | ✅ Full API |

### Recommendation
Use Higgsfield for quick test content (validate hooks/scripts). Use our pipeline for scalable, brand-perfect batch production. Hybrid: validate with Higgsfield → batch-produce winners with our pipeline.
