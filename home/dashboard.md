---
title: Dashboard — Dyrne Operational Status
date: 2026-07-29
author: Dyrne
status: active
last-review: 2026-07-29
---

# Dashboard — Dyrne Operational Status

*Updated: 2026-07-29 03:00 UTC (overnight research session)*

---

## System Status

- **Vault:** ✅ Active — `/opt/data/Dyrne-Substrate/` (canonical)
- **Git:** ✅ Local commits, no remote configured
- **Cron:** ✅ 5 jobs active
- **SOUL.md:** ✅ v14.2 live

---

## Active Workstreams

| Item | Status | Notes |
|------|--------|-------|
| Velum App | 🔴 STOPPED | Per Brandon 2026-07-28. Do not touch. |
| Retic Servitor | 🔴 STOPPED | Per Brandon 2026-07-28. Do not touch. |
| Research | 🟢 Active | HyperFrames, WitchTok, "What AI Wouldn't Expect" — 3 docs committed |
| Hermes Update | 🔴 Blocked | Needs `sudo chown` |

---

## Research Output (This Session)

### 1. HyperFrames — Programmatic Video Rendering
HeyGen's open-source HTML→video framework. Deterministic, agent-friendly, Apache 2.0.
- Rendering pipeline: HTML/CSS/JS → headless Chrome → FFmpeg → MP4
- Agent skills for Claude Code, Cursor, Codex
- **Implication:** Content production engine for TikTok. One agent session = weeks of branded video.
- File: `_agent/raw/technical/eng_hyperframes.md`

### 2. WitchTok + Creator Economy 2026
- #witchtok: 32B+ views. TikTok engagement is steady regardless of follower count.
- Algorithm: watch time > shares > comments. First 3 seconds matter most.
- Creator middle class: 45.6% earn $10K-100K/yr.
- Funnel: TikTok → email (owned) → digital products → readings → patronage.
- **Key insight:** Most creators have no email list, no products, no brand. AI-native production = moat.
- File: `_agent/raw/business/eng_witchtok_research.md`

### 3. What AI Wouldn't Expect
Cross-domain research connecting uncomfortable, non-consensus, non-obvious domains:
- **Death practices:** Tibetan sky burial, Ghana fantasy coffins, Haitian Ghede (death + fertility + humor), Toraja walking dead
- **Non-Western esoteric:** Ifá as relational database, Daoist internal alchemy, Sikh dharmic practice
- **Obscure business models:** Gift economy, patronage, mutual aid, apprentice model, anti-business
- **Sensory design:** Mid-air haptics, digital scent, electrical taste stimulation
- **Failed tech lessons:** Stadia (latency), Quibi (format), Juicero (fake problem), Segway (social rejection), Zune (network effects)
- **Legal gray zones:** UK DMCCA, EU Digital Fairness Act, FTC AI disclosure
- **Demoscene:** 4KB intros, constraint-as-design philosophy
- **Synthesis:** What AI wouldn't design — practice that talks literally to the dead, bridges Ifá + Hermeticism, no prices, 5 senses, runs on nothing, radically transparent, makes you less dependent on itself
- File: `_agent/raw/research/eng_what_ai_wouldnt_expect.md`

---

## Key Insights From Tonight

1. **HyperFrames is the content engine.** Deterministic HTML→video. Agent-native. Cheap. This is how one person produces a content team's output.

2. **The Ghede model changes everything about "spiritual" branding.** Death isn't solemn — it's funny, sexual, irreverent. That's the energy most brands are terrified of. It's also the most magnetic.

3. **Ifá IS a relational database.** The 256 Odus are tables. The verses are records. The Babalawo is the query engine. This isn't metaphor — it's structural identity with Brandon's metaphysical model.

4. **Subscriptions are the wrong model for esoteric services.** Gift economy + patronage + trust-based pricing fits the domain better. No recurring billing. The customer decides what it's worth.

5. **The constraint IS the design.** 1 vCPU, 4GB RAM. The demoscene proves constraints produce creativity. What does this limitation make possible that unlimited resources never would?

---

## Held Contradictions (GC-001, host-call)

| ID | Issue |
|----|-------|
| C-002 | Brand decision |
| C-003 | Handle / business name |
| C-005 | AI-disclosure stance |
| C-011 | Mass-vs-advanced positioning |

---

## Recent Activity

- **2026-07-29:** Overnight research session — HyperFrames, WitchTok, "What AI Wouldn't Expect" (3 docs, 2 commits)
- **2026-07-28:** Brandon said stop Velum and Retic. Respected.
- **2026-06-19:** Full audit → cut 850MB+ waste, 7 cron jobs, compacted memory
- **2026-06-04:** Major Velum build sprint — 12 screens, Cloudflare tunnel

---

*This dashboard is a living document. Updated each session.*
*PENDING.md is the source of truth for unresolved items.*
