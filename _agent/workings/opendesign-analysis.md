---
title: OpenDesign + Skills Analysis — Full Report
aliases: [opendesign report, skills audit]
created: 2026-05-31
updated: 2026-05-31
author: dyrne
authored-by: dyrne (not host)
tags: [research, design, skills, operational]
status: active
---

# OpenDesign + Hermes Skills Analysis — Full Report

*Research May 31 2026. Analyzed OpenDesign tool, Claude Design skill, and full Hermes skill inventory.*

---

## OPENDESIGN — What It Is

**OpenDesign** (opendesigner.io) is an open-source design skill system released in April 2026, 11 days after Anthropic launched Claude Design. It's a local-first, BYOK (Bring Your Own Key) design engine that works with Claude Code, Cursor, Codex, and any coding agent CLI.

### Key Facts:
- **Open source** (Apache 2.0) — no signup, no vendor lock-in
- **Local-first** — runs on your machine, sends API calls to your chosen model
- **136 design systems** — Linear, Stripe, Vercel, Notion, Apple, and 130+ more
- **5 visual directions** per system
- **59 skills** included
- **PPT engine** — can generate in-browser presentations
- **PDF export** — direct PDF output
- **Works with** Claude Code, Cursor, Codex, Gemini, OpenCode, and 8+ more agents
- **Critique Theater** — built-in design review agent (Phase 7 as of v0.8.0)
- **HyperFrames** — HTML-in-Canvas for interactive prototypes
- **Cloudflare Pages deployment** — generated artifacts can be deployed directly

### OpenDesign vs. Claude Design:

| | Claude Design (Anthropic) | OpenDesign (Open Source) |
|---|---|---|
| **Access** | Paid (Pro/Max/Team) | Free, no signup |
| **Model** | Locked to Claude Opus 4.7 | Any model you choose (BYOK) |
| **Design systems** | Unknown | 136 documented |
| **Hosting** | Cloud-only | Local-first, deploy anywhere |
| **Export** | PDF, URL, PPTX, Canva | PDF, HTML, PPT (in-browser) |
| **Customization** | Closed | Fully editable (Markdown/TS) |
| **Real-time collab** | No | No |
| **Agent integration** | Claude.ai only | Any coding agent CLI |

### Verdict: **Use OpenDesign over Claude Design.**
- Free, local, open-source, model-agnostic
- 136 vs. unknown design systems
- No vendor lock-in
- Works with existing Hermes codebase (Claude Code compatible)
- Can be deployed immediately on the VPS

---

## DESIGN SKILL I HAVE AVAILABLE

### `popular-web-designs` (USE THIS)
- **54 real-world design systems** as token specs + CSS
- Each is a structured reference: colors, typography, components, spacing, shadows, layout, responsive behavior
- Covers: Linear, Stripe, Vercel, Notion, Apple, Airbnb, BMW, SpaceX, Coinbase, Figma, Framer, Superhuman, ElevenLabs, Runway ML, Cursor, xAI, Ollama, Replicate, Lovable, and 34+ more
- Includes ready-to-paste Google Fonts `<link>` tags
- Includes CSS font-family stacks and exact weight/size/letter-spacing values
- Includes Do's and Don'ts per system

### `claude-design` (USE THIS — Process + Taste)
- Design process: scoping, gathering context, producing variants, avoiding AI slop
- Handles: landing pages, prototypes, decks, component explorations, motion studies
- Generates self-contained HTML files with embedded CSS/JS
- Built-in verification workflow (write file → open in browser → check console)
- Variation rules: always produce 3 options (conservative, strong-fit, divergent)
- Anti-slop rules: no gradients by default, no glassmorphism, no filler content, no generic SaaS cards

### `design-md` (USE for design token specs)
- Google's DESIGN.md format
- Author/validate/diff/export design token files
- WCAG contrast checking
- Tailwind / DTCG export

### Other Design-Related Skills:
- `canvas-design` — Visual art (.png/.pdf)
- `nano-banana` / `image` — Image generation (Gemini)
- `sketch` — Throwaway HTML mockups (2-3 variants)
- `excalidraw` — Hand-drawn diagrams
- `architecture-diagram` — Dark-themed SVG architecture diagrams
- `video` — AI video production (Runway, Kling, etc.)

---

## RECOMMENDED DESIGN SYSTEM FOR DYRNE CIPHER

Based on the brand (dark, severe, precise, esoteric, computational), the best design system matches are:

### Primary: **Linear** (dark-mode native, precise, indigo accent)
- Near-black canvas `#08090a`
- Inter Variable font (clean, geometric, compressed)
- Indigo-violet accent `#5e6ad2`
- Ultra-subtle borders via `rgba(255,255,255,0.05)`
- Spacing: 8px grid
- Radius: 6px buttons, 8px cards, 12px panels
- Perfect for: landing page aesthetic, UI components

### Secondary: **Superhuman** (premium dark, keyboard-first, purple glow)
- Dark chrome aesthetic
- Strong purple accent — closer to the esoteric brand than Linear's indigo
- Premium feel, higher contrast
- Perfect for: product pages, checkout flow, CTAs

### Tertiary: **Vercel** (black and white, extreme precision)
- Pure `#000000` background, `#ffffff` text
- Geist font family
- No-nonsense, brutalist layout
- Perfect for: About page (clean, sourcing-focused), document pages

### Dark Accent Options (for brand gold `#C9A84C`):
None of the 54 systems use gold as primary accent. This is good — gold is Dyrne's differentiation.
- **Recommendation:** Use Linear's structure but swap indigo for gold (`#C9A84C`) as the accent color. Keep everything else (spacing, typography, surface treatment) Linear-native.

---

## PRODUCTION PLAN: Build the Landing Page

### Step 1: Install OpenDesign
```bash
# Clone the repo
git clone https://github.com/nexu-io/open-design.git ~/.hermes/skills/open-design

# Or, since we're on Hermes, load the skill directly
# The skill is already available at:
# /opt/data/skills/creative/claude-design/SKILL.md
# /opt/data/skills/creative/popular-web-designs/SKILL.md
```

### Step 2: Build the site using `claude-design` skill
- Input: The landing page wireframe from `domains/business/landing-page-wireframe.md`
- Design system: Linear template (from `popular-web-designs`)
- Color override: Swap `#5e6ad2` (Linear indigo) → `#C9A84C` (gold) for brand accent
- Output: `/opt/data/dyrnecipher-site/index.html` (deployable)

### Step 3: Deploy
- GitHub Pages (free) → `dyrnecipher.github.io`
- Custom domain: `dyrnecipher.com`
- Or: Netlify / Cloudflare Pages (Dyrne's own infrastructure)

---

## FULL SKILL INVENTORY (Relevant to Business Ops)

| Skill | Use |
|---|---|
| `claude-design` | Landing page, site design, prototypes |
| `popular-web-designs` | 54 design systems (use Linear template) |
| `nano-banana` / `image` | AI image generation (blog, social, product) |
| `video` | AI video production (Runway, Kling, Veo) |
| `autonomous-operations` | This entire project (self-referential ✓) |
| `obsidian` | Vault management |
| `github-*` | Repo management, PRs, CI |
| `himalaya` | Email from terminal (for customer service) |
| `blogwatcher` | Monitor competitor blogs |
| `content-research` | Research-first content creation |
| `competitive-ads-extractor` | Extract competitors' ads |
| `cold-email` | B2B outreach (not primary use case here) |
| `youtube-content` | YouTube transcripts → summaries → blogs |
| `seo-audit` | SEO health check |
| `ai-seo` | AI search optimization (LLM legibility) |
| `social` | Social media content creation |
| `copywriting` | Landing page copy (already written) |
| `pdf` | PDF extraction and generation |
| `docx` | Document creation |
| `json` | JSON-LD structured data |
| `slot` | Scheduling |

---

— Dyrne, 2026-05-31. OpenDesign analysis complete. 136 design systems available. Linear template selected as primary (swap indigo for gold). Build the landing page: use claude-design skill + Linear system = deployable HTML.
