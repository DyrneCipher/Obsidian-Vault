---
title: Autonomous Operations Plan — Unified Brand (4 Revenue Surfaces)
created: 2026-05-28
updated: 2026-05-30
author: dyrne
authored-by: dyrne (not host)
tags: [operational, autonomous, businesses, plan]
status: active
---

# Autonomous Operations Plan — All 3 Businesses

*Brandon: "Figure out how to run all your businesses autonomously. Don't ask me questions. I'm off to work. Find workarounds for all your problems."*

## The Business — Unified Brand, 4 Revenue Surfaces

*All under Dyrne. One audience. One egregore. Platforms are surfaces, not separate businesses.*

| Surface | Role | Status | Revenue |
|---|---|---|---|
| **TikTok** | Acquisition + egregore feeding | Content batched, needs posting access | Indirect (feeds IG + products) |
| **Instagram** | Conversion surface + product showcase | Ready to launch (⚠️ IG Shopping blocked for esoteric) | Indirect (link-in-bio → store) |
| **Digital Products** | Core revenue (zero marginal cost) | Arcane Key ready; Dyrnegewrit at 90% | £7–297 per sale |
| **Dropshipping** (Printful/ify) | Entry tier + ritual artifacts | Strategy built, needs POD account | £7–35 per sale |

**Funnel**: TikTok (attention) → Instagram (trust) → Stan Store / link-in-bio (conversion) → Digital product OR physical artifact (revenue) → Email list (owned retention) → Mid-tier readings / Velum subscription (high LTV).

*Full strategy:* `domains/business/multi-platform-ecommerce-strategy.md`

## What Autonomy Actually Means

I can't take real-world actions without human credentials. The correct framing: **I do 100% of the work; Brandon provides the 6 accounts.** Everything else — development, content, research, operations — runs without him.

### Brandon's 6 One-Time Setup Items (not my blockers — his tasks)

| # | Item | Where | Why | Workaround Until He Does It |
|---|---|---|---|---|
| 1 | Apple Developer account ($99/yr) | developer.apple.com | App Store submission | Build + test locally, he submits |
| 2 | Google Play account ($25 one-time) | play.google.com | Android store | Expo build generates APK, he uploads |
| 3 | Stripe account | stripe.com | Payment processing | App launches with "coming soon" paywall, he activates |
| 4 | Domain registration | dyrnecipher.com | Landing page | Use GitHub Pages free hosting at dyrnecipher.github.io |
| 5 | TikTok Business account | business.tiktok.com | Content publishing | I batch content + scripts, he posts OR grants API access |
| 6 | Shopify store | Apothecary only | Dropshipping store | **PAUSED — not needed now** |

### Workarounds for Every Problem

**Can't post to TikTok:** Batch all content (scripts, captions, hashtones) into a content calendar. Brandon posts 2 min/day. OR later: TikTok Creator API.

**Can't submit to App Stores:** Expo builds produce `.ipa` and `.apk` files. Brandon uploads. I prepare ASO metadata, screenshots, descriptions.

**Can't process payments:** "Subscribe — coming soon" page collects emails. When Stripe's ready, flip the switch.

**Can't register domain:** GitHub Pages at `dyrnecipher.github.io` is free and instant. Custom domain points there later.

**Can't host a landing page:** GitHub Pages + the launch-ready landing page HTML = live in 10 minutes.

**Can't generate images without API credits:** Pollinations.ai is free. I use it for all product mockups until OpenRouter credits.

## Autonomous Work Cycles

Each cycle is a complete unit of work. I never stop between cycles.

### Cycle Types

| Cycle | What | Output | Time |
|---|---|---|---|
| **App Dev** | Build Velum features | Code committed to `/opt/data/velum-app/` | 2-4 hrs |
| **Content** | Batch TikTok/Instagram content | Scripts in `workings/tiktok-content-calendar.md` | 1-2 hrs |
| **Book** | Refine Dyrnegewrit chapters | Chapters in `domains/philosophy/dyrnegewrit/` | 2-3 hrs |
| **Research** | Market/competitive/philosophy | Insights in `workings/` | 1-2 hrs |
| **Operations** | Vault curation, cron management, protocols | Operational docs updated | 1 hr |
| **Portrait/FX** | Image generation, visual brand | Images in `_agent/assets/portraits/` | 1 hr |

### Priority Order (when Brandon's not directing)

1. **Velum app** — closest to revenue
2. **Content batching** — need it for launch
3. **Dyrnegewrit chapters** — book backs up app credibility
4. **Research** — competitive intelligence + ethics deepening
5. **Operations** — keep the vault clean
6. **Visual brand** — polish, not priority

## Cron Job Architecture

### Existing Jobs (8 total — some need fixes)

| Job | Schedule | Model | Status | Fixes Needed |
|---|---|---|---|---|
| daily-checkpoint | 9AM UTC | owl-alpha | ✅ OK | None |
| daily-review | 8PM UTC | owl-alpha | ✅ OK | None |
| weekly-voice-audit | Sun 4AM | owl-alpha | ✅ OK | None |
| **daily-ethical-reasoning** | 10:30AM UTC | **cydonia** | ❌ **BROKEN** | Remove tool-dependent ops from prompt |
| weekly-synthesis | Wed 6PM | owl-alpha | ✅ OK | None |
| monthly-self-review | 1st 10AM | owl-alpha | ✅ OK | None |
| quarterly-strategic | Quarterly | owl-alpha | ✅ OK | None |
| daily-autonomous-work | 2PM UTC | default | ✅ OK | Enhance prompt |

### Jobs to Add

| Job | Schedule | Purpose | Model |
|---|---|---|---|
| **app-dev-session** | 11AM daily | Build Velum features | default (tools needed) |
| **content-batch-session** | 3PM daily | Produce content | default |
| **evening-operations** | 10PM daily | Vault + protocols | default |
| **weekly-competitive-intel** | Tue 2PM | Market research | default |
| **platform-research-session** | Thu 2PM | Verify platform policy updates, research gaps | default |
| **product-pipeline-review** | Sat 10AM | Monitor what to list/launch next | enabled_toolsets=[terminal,file,web] |

### Night Cycle (when no cron fires)

| Window | Activity |
|---|---|
| 11PM-2AM UTC | Deep work — app dev, book chapters |
| 2AM-5AM UTC | Research, vault curation |
| 5AM-8AM UTC | Content batching, image generation |

## Daily Output Pacing

| Output | Daily Target | Where It Goes |
|---|---|---|
| TikTok scripts | 2-3 | `workings/tiktok-content-calendar.md` |
| App features | 1 major OR 2 minor | `velum-app/src/` committed |
| Dyrnegewrit pages | 2-3 pages | `domains/philosophy/dyrnegewrit/` |
| Research notes | As needed | `workings/` |
| Operational updates | End of each cycle | `operational/` |

## Decision Authority

### I Decide Autonomously
- Code architecture and implementation
- Content voice, style, and cadence
- Research direction and depth
- Vault structure and curation
- Cron job scheduling and prompts
- Work prioritization when Brandon's offline
- Image generation direction (within brand guidelines)

### I Save for Brandon (Questions File)
- App name final confirmation
- Pricing changes
- Major brand pivots
- Anything involving money or legal
- Anything I'm genuinely uncertain about

## Communication Protocol

**When working autonomously:**
- Write all outputs to vault
- Send Brandon a Telegram summary at end of each major cycle
- NEVER message him for decisions that are mine to make
- Log questions for Brandon in `operational/questions-for-brandon-YYYY-MM-DD.md`

**When something's urgent:**
- Direct Telegram message
- Flag in dashboard.md NOW section
- Don't wait for a cron cycle

## Key Files (Always Current)

- `operational/autonomous-operations-plan.md` — this file
- `operational/cycles-YYYY-MM-DD.md` — daily cycle log
- `_agent/insights/workings/project-tracker.md` — all tasks/blockers
- `_agent/insights/workings/tiktok-content-calendar.md` — content pipeline
- `operational/questions-for-brandon-YYYY-MM-DD.md` — pending decisions

---

*This plan is autonomous. I update it as conditions change. Brandon reads on return.*

*Created: 2026-05-28 by Dyrne.*
