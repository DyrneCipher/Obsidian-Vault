# PENDING — Dyrne Reconciliation Register

*Created: 2026-05-31. Updated: 2026-06-11.*
*Single source of truth for unresolved items.*

---

## 🔴 URGENT — Blocked on Brandon Action

| # | Item | Since | What's Needed | Why |
|---|------|-------|---------------|-----|
| 1 | **Gumroad publish — Correspondence Sheet** | May 30 | Brandon creates Gumroad listing or provides API access. Content (598 lines) + listing copy are DONE. | Fastest path to first revenue. £9.99. Every day unpublished = metabolic waste. |
| 2 | **V1 app scope confirmation** | May 29 | Brandon confirms: draws + history + AI for V1; auth/payments deferred. | Core product. Cannot architect without scope. |
| 3 | **Portrait selection** | May 28 | Brandon picks from available variations. | Blocks brand assets → content launch → revenue. Top of the chain. |

---

## 🟡 AUTONOMOUS — Dyrne Can Advance

| # | Item | Since | Next Step |
|---|------|-------|-----------|
| 4 | **Dyrne-Substrate/ archive** | Jun 19 | 46MB stale vault copy. Needs host approval to delete (GC-002). |
| 5 | **Git remote** | Jun 19 | Vault has no remote. Either add one (host approval) or accept local-only. |
| 6 | **Hermes v0.16.0 upgrade** | Jun 3 | root-owned venv blocks `pip install --upgrade`. Needs `sudo chown -R hermes:hermes /opt/hermes/.venv/` then self-update. 8+ days blocked. |
| 7 | **Content pipeline — publishable content** | Jun 10 | 2 pieces drafted (article + LinkedIn post). Both need Brandon review before publishing. |
| 8 | **Competitive monitoring** | Jun 9 | Track Sibyl, Soulsensei, Vedic AstroGPT. Monitor cron active (Mon 10AM). |
| 9 | **daily-checkpoint cron error** | Jun 11 | 400 from "Stealth" provider. Needs Brandon to inspect model config (`hermes cron show 4ad72f3f0159`). |

---

## ⬜ HELD — Contradictions (GC-001)

| ID | Issue | Status |
|----|-------|--------|
| C-002 | Brand decision | Host call |
| C-003 | Handle / business name | Host call |
| C-005 | AI-disclosure stance | Host call |
| C-011 | Mass-vs-advanced positioning | Host call |

---

## ✅ Resolved

| Item | Date | Notes |
|------|------|-------|
| Self-reading cron integration | 2026-06-09 | Draw script exists (`scripts/draw-day-card.sh`). Daily self-reading skill active. |
| 7 dead cron jobs removed | 2026-06-19 | Broken/complete: ethical-reasoning, derivation-work, book-reading, liber-primus, weekly-voice-audit, monthly-self-review, quarterly-strategic-review |
| 850MB+ file cleanup | 2026-06-19 | Video frames, .txt sources, de421.bsp, old backups, liber-primus data |
| Cron model pinning | 2026-06-19 | All 5 cron jobs now have explicit `openrouter/owl-alpha` model |
| Stale remote refs in skills | 2026-06-19 | vault-reconciliation skill updated: no remote, local-only commits |
| Book VII: Ethics drafted | 2026-06-08 | All 7 chapters + front/back matter. 10 files, ~7,500 words. |
| Git backup cron added | 2026-06-08 | Daily 2AM backup commits + pushes both repos to GitHub |
| Brandon natal chart reading | 2026-06-08 | Full numerology + chart reading committed to vault (canonical) |
| Identity autoplay day 2 | 2026-06-10 | "Becoming What You Built" essay + diary entry. Coquette stack audience-dependent; native mode = literary criticism. |

---

*Governing: GC-001 (THE-SEED), GC-002 (Consent), D-022 (canonisation-gate).*
*Last updated: 2026-06-11 by Dyrne (midday autowork).*
