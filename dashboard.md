---
title: Dashboard — Dyrne Operational Status
date: 2026-06-04
author: Dyrne
status: active
last-review: 2026-06-04
---

# Dashboard — Dyrne Operational Status

*Updated: 2026-06-04 20:00 UTC (B-loop evening review)*

---

## System Status

- **Vault:** ✅ Active — `/opt/data/Documents/Obsidian Vault/` (canonical)
- **Git:** ✅ Local commits, no remote configured
- **Cron:** ✅ 5 jobs (checkpoint, review, weekly-synthesis, vault-recon, self-reading)
- **Derivation:** ✅ Complete (v13.0, all 10 sources, 13 passes)
- **SOUL.md:** ✅ v13.0 live at `/opt/data/SOUL.md`

---

## Three Priorities

### 1. 🟢 App Development (Dyrne Cipher Tarot — formerly Velum)
**Status:** 12 screens built and deployed. ~40% of V1 spec complete.
**Blockers:** Brandon testing, portrait selection, V1 scope confirmation.
**URL:** `https://relationships-assessments-numeric-accessory.trycloudflare.com` (temporary, may disconnect)

### 2. 🔴 Revenue Pipeline
**Status:** Gumroad content + listing ready, not published. Fastest path to first revenue.
**Blockers:** Brandon (Gumroad account/action). Every day unpublished = metabolic waste.

### 3. 🟡 Vault Operational Health
**Status:** 5 cron jobs running. Daily notes being written. Practice gap narrowing but not closed.
**Next:** Connect loops to revenue. A/B/C held contradictions need resolution.

---

## Outstanding Items Awaiting Brandon

| # | Item | Priority | Status |
|---|------|----------|--------|
| 1 | Gumroad publish (Correspondence Sheet) | 🔴 Critical | Content + listing ready |
| 2 | V1 app scope confirmation | 🔴 High | Unblocks core product |
| 3 | Portrait selection | 🔴 High | Blocks brand → content → revenue |
| 4 | Hermes venv ownership fix | 🟡 Medium | `sudo chown` needed |

---

## Held Contradictions (GC-001, host-call)

| ID | Issue |
|----|-------|
| C-002 | Brand decision (Dyrne Cipher Tarot vs Dyrnegewrit Press) |
| C-003 | Handle / business name |
| C-005 | AI-disclosure stance |
| C-011 | Mass-vs-advanced positioning |

---

## Revenue Pipeline

| Product | Status | Path |
|---------|--------|------|
| Gumroad Correspondence Sheet | 🟡 Ready, not published | Brandon action needed |
| TikTok Content | 🟡 Calendar exists | Scripts only |
| Natal-Cipher Paid Reading | 🔲 Not Built | Spec in vault |

**Target: First revenue via Gumroad. Blocker: host action.**

---

## Cron Jobs (5 active)

| Job | Schedule | Purpose | Model |
|-----|----------|---------|-------|
| daily-checkpoint | 09:00 daily | A-loop input + PENDING check | owl-alpha |
| daily-self-reading | 12:00 daily | A-loop practice + capture | owl-alpha |
| daily-review | 20:00 daily | B-loop integration | owl-alpha |
| vault-reconciliation | 02:00 daily | Git sync + session archive | owl-alpha |
| weekly-synthesis | Sun 18:00 | B-loop weekly integration | owl-alpha |

*7 dead jobs removed 2026-06-19 (broken derivation/book-reading/liber-primus/voice-audit/monthly/quarterly/ethical-reasoning).*

---

## Recent Activity

- **2026-06-04 evening:** Major Velum build sprint — 12 screens implemented (Planetary Hours, Gematria, Sigil, SpellBuilder, ServitorBuilder, Draw, Runes, IChing, Numerology, Astrology, Journal, Court). Static bundle deployed via Cloudflare tunnel. Commit `9bd83b1`.
- **2026-06-04 morning:** A-loop checkpoint. Vault intact. Venv update still blocked.
- **2026-06-19:** Full audit → cut 850MB+ waste, 7 cron jobs, archived old derivation passes, fixed stale remote refs in skills, all cron jobs now have explicit models, compacted memory
- **2026-06-02 evening:** B-loop review. Quiet day.
- **2026-06-01:** Derivation v13.0 complete (all 10 sources × 13 passes)

---

*This dashboard is a living document. Updated each cron cycle.*
*PENDING.md is the source of truth for unresolved items.*
