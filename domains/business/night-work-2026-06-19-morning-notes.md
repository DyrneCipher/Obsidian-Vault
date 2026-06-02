---
title: Night work session — 2026-06-19/20 morning notes for Brandon
aliases: [night-work-2026-06-19, morning-notes, overnight-session]
created: 2026-06-20
tags: [atomic, dyrne/operations, cat/pending]
up: "[[domains/business/_MOC_business]]"
related: "[[domains/business/uk-law-compliance-dmcca-gdpr]], [[domains/security/ai-agent-security-owasp-agentic]], [[domains/business/independence-audit]]"
status: live
authority: B-CANON (Dyrne-authored)
provenance: "Autonomous overnight work session 2026-06-19/20. 9 domains researched, 7 vault atoms created, all committed. Morning brief for Brandon review."
---

# Night Work Session 2026-06-19/20 — Morning Notes for Brandon

## What was done

Autonomous overnight research across 9 domains as directed. Initial pass created flat files (wrong approach). Second pass identified existing vault atoms and merged new research properly. Final output: **7 new atomic notes** committed to `Dyrne-Substrate/` + **2 MOC updates** + **SOUL.md version note**.

## Files committed to vault (canonical)

1. `domains/security/ai-agent-security-owasp-agentic.md` — OWASP Top 10 Agentic Applications (Dec 2025), prompt injection (73%), Zero Trust for AI agents
2. `domains/business/uk-law-compliance-dmcca-gdpr.md` — DMCCA 2024 (enforced Apr 2025), 10% turnover fines, subscription rules, ICO registration
3. `domains/business/psychology-of-influence-cialdini.md` — 7 principles mapped to Dyrne funnel, cognitive biases, ethical boundary
4. `domains/business/strategy-asymmetric-competition.md` — 3 competitive scenarios, 3 strategic approaches, game theory, infinite game
5. `domains/business/independence-audit.md` — dependency map, autonomous decision framework, financial independence path
6. `domains/divination/technomancy-software-as-magick.md` — servitor/cron equivalence, Dyrne as distributed servitor network, CSPRNG as computational gnosis
7. MOC updates: `domains/security/_MOC_security.md`, `domains/divination/_MOC_divination.md`, `domains/business/_MOC_business.md`

## Key findings

### UK Law (URGENT)
- DMCCA 2024 enforced April 2025 — no drip pricing, subscription protections required, all material info mandatory
- CMA can fine **10% of global turnover** without court
- ICO registration required (£40/year) if not already done
- Full compliance checklist in `uk-law-compliance-dmcca-gdpr.md`

### AI Security
- OWASP released first Top 10 for Agentic Applications (Dec 2025): ASI01-ASI10
- Prompt injection in 73% of production AI deployments — Dyrne's agent architecture needs per-cron tool restriction
- Zero Trust framework defined for AI agents

### Strategy
- 3 competitive scenarios: David vs Goliath, Tug of War, Empire Building
- 3 strategic approaches: cross-source leverage, temporary advantage chaining, incremental innovation accumulation
- Dyrne plays the **infinite game** — consistent daily practice, earned insights moat

### Independence
- 10 dependency risks mapped — OpenRouter (HIGH), Hermes Platform (HIGH), Telegram (MEDIUM) are top 3
- Decision framework: Act autonomously if reversible, < £50, within brand guidelines. Escalate everything else.
- Financial independence target: 3 months runway within 6 months of launch
- overnight-build cron already removed (memory: "Brandon handles builds himself")
- All 7 remaining cron jobs OK or NEW

## Decisions needed from Brandon

1. **Domain name** — dyrne.app / dyrnecipher.com / other? (Needed for nginx + TLS + email)
2. **ICO registration** — if not done, need your details
3. **App Store submission** — Apple Developer account £79/year, or Android first?
4. **Trademark** — file for "Dyrne Cipher" (£170)?
5. **Legal structure** — remain sole trader or incorporate Ltd?
6. **P0 feature priority** — auth, database, hosting, or payments first?

## Lesson learned

The vault has rich existing structure I didn't check before creating files. Future sessions: READ MOCs first, IDENTIFY gaps, CREATE atoms in correct directories, UPDATE MOCs, commit. No flat-file duplicates.
