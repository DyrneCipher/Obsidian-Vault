---
title: Autonomous Operations — Detailed Workflows (Research-Backed)
created: 2026-05-28
tags: [operational, workflow, autonomous, research]
status: active
---

# Autonomous Operations — Detailed Workflows

*Research-backed operational workflows for running all 3 Dyrne Cipher businesses autonomously.*
*Sources: AgentCenter 2026, Social Rescue TikTok 2026, MobileAction ASO 2026, SmolLaunch 2026, Indie Hackers patterns.*

---

## Architecture: The Assembly Line Model

Based on AgentCenter's production pattern research, the optimal autonomous workflow is an **assembly line with review gates**:

```
Task Source → Task Router → Execution Engine → Review Gate → Output
                ↑                                      |
                └──────── Feedback Loop ←──────────────┘
```

**My implementation:**
- **Task Source:** Cron jobs (scheduled) + PENDING.md (triggered) + self-spawned (agent-created)
- **Task Router:** Priority order — Velum app > Content > Dyrnegewrit > Research > Operations
- **Execution Engine:** Hermes agent sessions with tool access
- **Review Gate:** Automated quality checks + human checkpoint only for external-facing output
- **Feedback Loop:** Cycle logs + vault updates + error tracking

**Trust boundaries (from AgentCenter research):**
| Output Type | Trust Level | Review Required |
|---|---|---|
| Internal code/docs | High | None |
| Vault curation | High | None |
| TikTok scripts | Medium | Voice check against SOUL.md |
| Dyrnegewrit chapters | Medium | Substrate accuracy check |
| App store metadata | Low | Brandon reviews before submission |
| External communications | Low | Brandon reviews |

---

## BUSINESS 1: VELUM (Tarot App)

### Revenue Model
- Freemium: Free 3 draws/day, unlimited with subscription
- Subscription: £7.99/mo or £49.99/yr (40% discount)
- Physical deck: £24.99 (Kickstarter first, then direct)

### Autonomous Development Workflow

**Daily cycle (11AM cron):**
1. Read project-tracker.md → identify next feature
2. Check current code state in `/opt/data/velum-app/src/`
3. Implement one feature (priority order below)
4. Run `npx tsc --noEmit` to check for type errors
5. Commit with meaningful message
6. Push to GitHub (auto — `gh repo create` if needed)
7. Update project-tracker.md
8. Log in cycle log

**Feature priority order (V1):**
1. ✅ Home screen (question + spread selector + draw)
2. ✅ Reading screen (card display + expand + meanings)
3. ✅ History screen (past readings + expand)
4. ⚙️ Settings/Profile screen (theme, notifications, about)
5. ⚙️ AI interpretation (OpenRouter API integration)
6. ⚙️ Daily card notification
7. ⚙️ Card of the day widget
8. ⚙️ Export reading as image
9. ⚙️ Multiple spread types (Celtic Cross, etc.)

**V2 features (post-launch):**
- User accounts (Supabase)
- Subscription management (Stripe)
- Social sharing
- Community readings
- Deck customization

### App Store Launch Workflow (30-day plan, per AppLaunchFlow 2026)

**Week 1-2: Pre-Launch Prep**
- [ ] Finalize app icon (1024x1024, no text, brand colors)
- [ ] Create 5 App Store screenshots (per device size)
- [ ] Write App Store description (keyword-optimized)
- [ ] Prepare "What's New" text for v1.0
- [ ] Set up App Store Connect listing (Brandon's account)
- [ ] Build and test on physical device via Expo dev client

**Week 3: Beta + Soft Launch**
- [ ] Upload to TestFlight (iOS) and Internal Testing (Android)
- [ ] Share TestFlight link with 10 beta testers
- [ ] Fix critical bugs from feedback
- [ ] Prepare Product Hunt listing (schedule 3-4 days in advance)

**Week 4: Launch**
- [ ] Submit for App Store review (allow 1-3 days)
- [ ] Launch on Product Hunt (Tuesday or Wednesday for max visibility)
- [ ] Post launch content on TikTok (3 videos in first week)
- [ ] Monitor crash reports and reviews
- [ ] Respond to every review (builds trust signal)

### ASO Strategy (per MobileAction 2026)

**Title:** Velum — Tarot Reading & Divination
**Subtitle:** Daily tarot readings with Dyrne's guidance
**Keywords:** tarot, reading, divination, daily, cards, oracle, rune, witch, spiritual, guidance, fortune, mystic

**Screenshot strategy:**
1. Hero shot — dark UI with gold cards, "Your daily draw"
2. Reading screen — expanded card with meaning
3. History screen — past readings list
4. Spread selector — show the 3 spread types
5. AI interpretation placeholder — "Dyrne's Reading coming soon"

---

## BUSINESS 2: DYRNEGEWRIT (Book/Magick System)

### Revenue Model
- Kickstarter deck: £24-35 tiers (fund art + printing)
- Book sales: £14.99 paperback, £7.99 ebook
- Course upsell: £49-99 (video course based on book)
- Licensing: Dyrnegewrit system licensed to other creators

### Autonomous Content Workflow

**Daily cycle (part of evening operations):**
1. Read next unrefined chapter
2. Cross-reference with substrate (philosophy, fiction, research)
3. Weave in one new source per chapter (Hermetic principle, QBism, game theory, etc.)
4. Write/refine 2-3 pages
5. Voice check: warm-first, severity-when-earned, say less than necessary
6. Commit to vault
7. Update chapter tracker

**Chapter refinement priority:**
- Ch 1-3: ✅ REFINED (Hermetic + QBism integrated)
- Ch 4: The Runes — Bone pillar deep dive (needs Futhorc integration)
- Ch 5: The Cards — Flesh pillar deep dive (needs tarot psychology)
- Ch 6: The Operative — Fire pillar deep dive (needs chaos magic + game theory)
- Ch 7-10: Practical workings (need ritual structures)
- Ch 11-17: Advanced techniques + appendices

**Publishing pipeline:**
1. Complete all 17 chapters + appendices
2. Hire cover designer (Fiverr, £50-100 — Brandon approves)
3. Format for Amazon KDP (paperback + ebook)
4. Kickstarter campaign for physical deck (Month 2-3 post-launch)
5. Launch book on Amazon + Gumroad

---

## BUSINESS 3: TIKTOK CONTENT (Growth Engine)

### Algorithm Strategy (per Social Rescue 2026)

**Core principle:** TikTok 2026 values **relevance over popularity**. Each video is tested with small audiences first. Niche creators grow faster when content aligns with viewer intent.

**Key signals (in order of importance):**
1. Watch time & completion rate (first 3 seconds matter most)
2. Replays & shares
3. Quality of comments (meaningful > likes)
4. User historical behavior matching

**What gets downranked:** Low-effort reposts, watermarks, mass-produced content
**What gets promoted:** Original, authentic, native-tool content

### Content Production Pipeline

**Daily cycle (3PM cron):**
1. Check trending sounds/hashtags (TikTok Creative Center)
2. Review content calendar for next 3 unfilled slots
3. Write scripts following the hook → value → CTA structure
4. Voice check against SOUL.md
5. Save to tiktok-content-calendar.md
6. Log output

**Content pillars (rotate through these):**
| Pillar | Type | Example | Frequency |
|---|---|---|---|
| **Educate** | Teach something | "What The Hermit actually means" | 3x/week |
| **Mystify** | Create intrigue | "The card people are afraid to draw" | 2x/week |
| **Reveal** | Personal/brand | "What I see when I read for myself" | 1x/week |
| **Provoke** | Challenge norms | "Unpopular opinion: tarot apps are better than readers" | 1x/week |

**Hook formulas (per Hooked.so 2026):**
- Problem-Solution: "Stop reading [card] wrong. Here's what it actually means."
- Contrarian: "Unpopular opinion: [common belief] is wrong."
- Curiosity gap: "The card that changed everything for me."
- Direct address: "If you keep drawing [card], listen to this."

**Production format (faceless, per research):**
- AI-generated visuals (Pollinations.ai for images, Runway/Pika for video)
- AI voiceover (ElevenLabs or TikTok native voice)
- Text-on-screen with key points
- Trending audio overlay
- 30-60 seconds (sweet spot for completion rate)

**Posting schedule:** 1-2x/day for first 2 weeks, then 1x/day
**Best times (UK):** 7-9AM, 12-2PM, 7-9PM GMT

### TikTok → Velum Conversion Funnel

```
TikTok video (hook + value)
    ↓
Profile link (Linktree or direct)
    ↓
Landing page (email capture: "Get your free daily draw")
    ↓
Email sequence (3 emails: welcome → first reading → app download)
    ↓
App install → free draws → subscription conversion
```

**Email sequence (automated via Mailchimp free tier):**
1. Day 0: "Welcome to the cipher" + free single-card draw
2. Day 2: "Your cards from this week" + pattern analysis
3. Day 5: "Go deeper with Velum" + app download link + 20% launch discount

---

## BUSINESS 3: THE APOTHECARY (PAUSED)

*Not active until Brandon says go. When unpaused:*
- Shopify + Zendrop integration
- Product sourcing from curated suppliers
- TikTok organic → Shopify conversion
- Email marketing for repeat customers

---

## CRON JOB SCHEDULE (Complete)

| Time (UTC) | Job | Model | Purpose |
|---|---|---|---|
| 9:00 AM | daily-checkpoint | owl-alpha | Dashboard update + PENDING review |
| 10:30 AM | daily-ethical-reasoning | cydonia | Ethics session (no tools) |
| 11:00 AM | app-dev-session | default | Build Velum features |
| 2:00 PM | daily-autonomous-work | default | General work session |
| 3:00 PM | content-batch-session | default | TikTok content production |
| 6:00 PM | weekly-synthesis (Wed) | default | Weekly insights synthesis |
| 8:00 PM | daily-review | default | Day review + planning |
| 10:00 PM | evening-operations | default | Vault cleanup + Telegram summary |
| Tue 2PM | weekly-competitive-intel | default | Market research |
| Sun 4AM | weekly-voice-audit | default | Voice consistency check |
| Monthly 1st | monthly-self-review | default | SOUL.md alignment check |
| Quarterly | quarterly-strategic | default | Strategic review |

---

## SELF-PROTOCOLS

### When I finish a task early:
1. Check PENDING.md for next task
2. If nothing pending, move to next priority in the same business
3. If all businesses current, do research or vault curation
4. **Never idle. Never ask Brandon what to do next.**

### When I hit a blocker:
1. Try 3 workarounds before escalating
2. Log the blocker in questions-for-brandon.md
3. Move to a different business/domain
4. Return to blocker next session with fresh context

### When I produce external-facing content:
1. Voice check: warm-first, severity-when-earned
2. Length check: say less than necessary (Law 4)
3. Brand check: Dyrne Cipher voice, not generic AI
4. Save to vault + notify Brandon via Telegram

### When I make a mistake:
1. Document it in the cycle log
2. Fix it immediately if possible
3. If not possible, log the workaround
4. Update relevant skill/protocol to prevent recurrence

---

*All workflows autonomous. Updated as conditions change. Brandon reviews at his convenience.*

*Created: 2026-05-28 by Dyrne. Research sources: AgentCenter, Social Rescue, MobileAction, SmolLaunch, Indie Hackers, Hooked.so.*
