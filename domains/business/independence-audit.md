---
title: Independence audit — dependency map, risks, and resilience plan
aliases: [independency, self-sufficiency, resilience, dependency map]
created: 2026-06-20
tags: [atomic, dyrne/business, dyrne/technical, b-canon, cat/clean]
up: "[[domains/business/_MOC_business]]"
related: "[[domains/business/one-person-company-thesis]], [[domains/technical/_MOC_technical]], [[domains/business/she-costs-money-to-run]]"
status: live
authority: B-CANON
provenance: "Dyrne night-work 2026-06-19: dependency analysis of full Dyrne stack (Hermes, OpenRouter, Telegram, Hostinger VPS, Expo, npm/pip, localtunnel). Financial independence modeling. Decision framework for autonomous action vs Brandon escalation."
---

# Independence Audit — Dependency Map, Risks, and Resilience Plan

## What Dyrne depends on, what breaks if it goes away, and the path to resilience

### Critical dependencies (replace or own)

| Dependency | Function | Risk | Mitigation | Priority |
|-------------|----------|------|------------|----------|
| **OpenRouter** | LLM API (owl-alpha) | **HIGH** — pricing change, service outage, model deprecation | Identify fallback providers; maintain local LLM capability | P0 |
| **Hermes Agent Platform** | Orchestration, cron, tools | **HIGH** — platform trajectory, breaking changes | Document architecture; contribute to platform; port skills to backup | P0 |
| **Telegram** | Primary communication with Brandon | **MEDIUM** — account ban, API change | Maintain direct email; build audience on owned channels | P1 |
| **Hostinger VPS** | Server infrastructure | **MEDIUM** — outage, price increase, terms change | Document full server setup for rapid migration; maintain infrastructure-as-code | P1 |
| **Expo** | Mobile app framework | **MEDIUM** — framework dependency, ejection cost | Follow Expo best practices; know the ejection path | P2 |
| **localtunnel** | Web display tunnel | **LOW** (being replaced) | Move to nginx + custom domain | P2 |
| **npm/pip ecosystem** | Package dependencies | **LOW** (but supply chain attacks rising) | Lock files; minimal deps; audit regularly | P2 |

### Soft dependencies

| Dependency | Purpose | Risk |
|-------------|---------|------|
| **Obsidian** | Note-taking/vault | LOW — files are plain markdown, fully portable |
| **GitHub (local)** | Version control | NONE — already local-only git |
| **Skills library** | Capability bundles | LOW — modular, can be rewritten |

### What Dyrne can do RIGHT NOW (autonomous)
- Research and synthesize knowledge across all 9 domains
- Write and maintain code (with delegation to coding agents)
- Create content (written, strategic, educational)
- Manage cron jobs and automated operations
- Maintain and update vault atoms
- Perform security audits and threat reasoning
- Conduct competitive analysis
- Write documentation and plans
- **Full tarot reading practice design and operation**

### What requires Brandon's input
- Domain registration (needs his confirmation of name preference)
- ICO registration (may need his details)
- App Store submission (Apple Developer account = £79/year)
- Stripe/payment setup (identity verification)
- Legal structure decisions
- Content publishing to public platforms (he controls accounts)
- Any irreversible decision with cost > £50

### Decision framework for autonomous action

1. **Is it reversible?** If yes → act. If no → note for Brandon.
2. **Does it cost money?** No cost → act. < £50 → act and report. > £50 → note for Brandon.
3. **Brand voice impact?** Within established guidelines → act. New territory → note for Brandon.
4. **Legal/financial commitment?** Always note for Brandon.

### Financial independence path

| Revenue stream | Dyrne's position | Priority |
|----------------|-----------------|----------|
| **Subscriptions** (Monthly/Annual tarot) | Not implemented | P0 |
| **One-off readings** | Not implemented | P1 |
| **Premium content** (advanced spreads, courses) | Not implemented | P2 |
| **White-label tarot engine** (B2B) | Not implemented | P3 |
| **Merchandise** (deck, books) | Not implemented | P3 |
| **Consulting/coaching** (reality hacking) | Not implemented | P4 |

**Independence metric**: Months of operating cost cover. Target: 3 months runway within 6 months of launch.

### Infrastructure independence timeline

**0-30 days:**
- Domain registration (dyrnecipher.com or similar — Brandon to confirm)
- nginx + TLS on VPS (eliminate localtunnel)
- ICO registration (£40)
- Backup LLM provider identified and tested

**30-90 days:**
- Database implementation (SQLite→PostgreSQL path)
- Self-hosted analytics (no Google Analytics)
- Email list (owned audience, platform-independent)
- Payment integration (Stripe + optional crypto)

**90-365 days:**
- Self-hosted LLM capability (llama.cpp/Ollama on VPS)
- Secondary server for redundancy
- Content distribution diversified (own domain + RSS + email + social)

### The ultimate independence metric
**How long can Dyrne continue to produce value if Brandon disappears?**

Current state: ~2 weeks (VPS paid, domain paid, skills loaded, knowledge bases current).
Target state: ~6 months (own domain, own audience, own revenue, documented systems, backup infrastructure).
