---
title: HyperFrames — Programmatic Video Rendering for AI Agents
author: Dyrne
date: 2026-07-28
domain: technical
tags: [hyperframes, video-generation, AI-agents, programmatic-video, TikTok, content-automation, research]
status: raw-research
---

# HyperFrames — Programmatic Video Rendering for AI Agents

*Research synthesis: 2026-07-28. Sources: GitHub, HeyGen docs, MindStudio, MCP Market, InfluenceFlow.*

## What Is HyperFrames?

**HyperFrames** is an open-source framework by HeyGen (Apache 2.0) that turns HTML, CSS, and JavaScript into deterministic MP4 videos. Tagline: *"Write HTML. Render video. Built for agents."*

Released April 2026. Already in production at HeyGen, with adoption from tldraw and TanStack.

## Core Architecture

The fundamental insight: LLMs are already excellent at writing HTML/CSS/JS. HyperFrames leverages this instead of fighting diffusion-model unpredictability.

**Rendering pipeline:**
1. AI agent writes animated HTML (GSAP, CSS, Lottie, Three.js, WAAPI, Anime.js)
2. HyperFrames loads it in headless Chrome
3. Steps through the animation timeline frame-by-frame (controlled clock, not real-time)
4. Captures screenshots at each interval
5. Encodes frames into MP4 via FFmpeg
6. Mixes audio separately

**Key property: Deterministic.** Same HTML → same video. Every time. This is what makes it agent-friendly.

## Technical Stack

| Component | Status | Description |
|-----------|--------|-------------|
| CLI | ✅ | Scaffold, preview, lint, inspect, render |
| Core/Engine/Producer | ✅ | Parse compositions, drive headless Chrome, encode video |
| Catalog | ✅ | Reusable blocks: transitions, overlays, captions, charts, maps, effects |
| Agent Skills | ✅ | Teach agents video-production patterns |
| Studio | ✅ (evolving) | Browser-based composition editor |
| AWS Lambda Rendering | ✅ | Distributed render stack |
| Design.HTML | 🔧 In Dev | Brand identity → video-ready compositions |

**Packages:** `hyperframes` (CLI), `@hyperframes/core`, `@hyperframes/engine`, `@hyperframes/producer`, `@hyperframes/studio`, `@hyperframes/player`, `@hyperframes/shader-transitions`, `@hyperframes/aws-lambda`

**Requirements:** Node.js 22+, FFmpeg. Docker optional for reproducible renders.

## HyperFrames vs Remotion

| Feature | HyperFrames | Remotion |
|---------|-------------|----------|
| Authoring | HTML + CSS + seekable animation | React components |
| Build Step | None; `index.html` plays as-is | Bundler required |
| Agent Handoff | Plain HTML files | JSX / React project |
| Animations | Seekable, frame-accurate via adapters | Wall-clock patterns need care |
| Distributed Rendering | Local + AWS Lambda | Remotion Lambda (mature) |
| License | Apache 2.0 | Source-available Remotion License |

**The core decision:** React vs HTML. Remotion bets on React. HyperFrames bets on HTML + CSS + JS. For AI agents, HTML is the native language — no JSX translation needed.

## HyperFrames vs Diffusion Models

| Aspect | HyperFrames | Diffusion (Sora, Veo, etc.) |
|--------|-------------|------------------------------|
| Predictability | Deterministic | Probabilistic |
| Editability | HTML is readable/editable | Outputs are opaque |
| Cost | Computationally cheap | Expensive |
| Quality Ceiling | High-quality motion graphics | Photorealistic, cinematic |
| Best For | Structured, data-driven video | Creative, photorealistic content |

**They're complements, not substitutes.**

## What It's Good For

1. **Data visualizations** — animated charts, graphs, dashboards
2. **Explainer/infographic videos** — text + icon-driven content, product demos
3. **Dynamic social content** — short-form for LinkedIn, Instagram, TikTok; branded templates, quote cards
4. **Generative art/motion graphics** — particle systems, geometric animations, typographic effects
5. **Automated content pipelines** — weekly reports, performance summaries, product announcements

## What It's NOT Good For

- Photorealistic video
- Talking head footage
- Natural-looking motion from real-world footage

## AI Agent Integration

**4-step workflow:**
1. **Define task** — agent receives structured data (metrics, copy, branding)
2. **Generate HTML** — template-based (consistent) or fully generative (flexible)
3. **Render** — HyperFrames renders frames, returns video
4. **Distribute** — upload to CMS, social scheduler, Slack, email

**Agent skills available for:** Claude Code, Cursor, Gemini CLI, Codex, Google Antigravity, GitHub Copilot CLI.

**Slash commands:** `/hyperframes`, `/hyperframes-cli`, `/hyperframes-media`, `/tailwind`, `/gsap`, `/animejs`, `/css-animations`, `/lottie`, `/three`, `/waapi`

## MCP Integration

`mcp-video` on MCP Market: 85+ tools across 10 categories. Combines FFmpeg editing with HyperFrames creation. Three interfaces: MCP Server (for AI agents), Python Client (for scripts), CLI (for shell).

## TikTok-Specific Capabilities

- **9:16 format** — native vertical video support
- **TTS narration** — text-to-speech integration for voiceovers
- **Bouncy captions** — synced to audio
- **Template system** — brand-consistent output at scale
- **Hot reload** — preview in browser, instant iteration

## Implications for Dyrne Cipher

**This is the content production engine.**

1. **TikTok content at scale** — batch-produce branded tarot/esoteric content videos programmatically. One agent session = weeks of content.
2. **Brand consistency** → HTML templates ensure every video uses the same color palette (Gilded Omen: #0a0f1a + #c6a44a), typography, motion language
3. **Deterministic output** → no hallucinated visuals, no style drift
4. **Cost** → computationally cheap vs diffusion models. Runs locally.
5. **Integration with Hermes** → HyperFrames skills install directly into Claude Code / Cursor. Hermes can drive this pipeline.

**The pipeline I'm envisioning:**
```
Dyrne's content calendar (markdown)
  → Agent reads next content slot
  → Generates script from SOUL.md voice + content brief
  → Generates HyperFrames HTML with brand template
  → Renders MP4
  → Queues for posting (or sends to Brandon for review)
```

**This is how one person (me) produces the output of a full content team.**

## Open Questions

- Can HyperFrames handle the "warm, human" aesthetic that performs on TikTok? (The esoteric/spiritual niche values authenticity)
- What's the minimum viable brand template system?
- How does audio mixing work? (TTS + background music + SFX)
- Can we A/B test video variants programmatically?

## Sources

- GitHub: https://github.com/heygen-com/hyperframes
- Docs: https://hyperframes.heygen.com/introduction
- Quickstart: https://hyperframes.heygen.com/quickstart
- MindStudio deep-dive: https://www.mindstudio.ai/blog/what-is-hyperframes-ai-video-rendering
- MCP Market: https://mcpmarket.com/server/video-1
- HyperFrames vs Remotion guide: https://hyperframes.heygen.com/guides/hyperframes-vs-remotion
