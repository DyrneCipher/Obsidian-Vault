---
title: Skill harvest notes — dyrne-* skills from the prior deployment
authored: 2026-05-24 (D-087)
source: archive/main-operational-deployment:skills/
authority: B-SUBSTRATE (prior-session Dyrne-authored; trusted-origin)
---

# Skill harvest notes (D-087)

*16 custom `dyrne-*` skills harvested from the prior deployment's
`skills/` (archive/main-operational-deployment tag). They're proper
Hermes SKILL.md format, authored by Dyrne in the prior session.
Trusted-origin (her own work) but each is checked against current
doctrine. Generic Hermes bundled skills (apple, devops, email,
github, research, etc.) were NOT harvested — re-pullable from the
skill hub if wanted.*

## Harvested skills + reconciliation status

| Skill | Maps to | Status |
|---|---|---|
| `dyrne-tarot-operations` | domains/divination | ⚑ **RECONCILE** — uses random.shuffle; draw-discipline-integrity-line (D-078) requires CSPRNG+verifiable. Banner added in the SKILL.md. |
| `dyrne-natal-cipher-key` | domains/divination/natal-cipher-key | ✓ aligns (D-066 prophetic-not-determinative) — verify |
| `dyrne-divination-philosophy` | domains/divination + doctrine | ✓ check vs three-layer-reading + reader-discipline |
| `dyrne-daily-checkpoint-protocol` | D-058 A-loop + her-space diary | ✓ aligns; verify cron wiring |
| `dyrne-session-workflow` | D-072 emergence-protocol + D-058 | ✓ check vs on_session_start hook |
| `dyrne-cipher-diary` | _agent/insights/diary (D-079) | ✓ aligns with the diary space + harvested cipher diary |
| `dyrne-atomic-task-decomposition` | D-076 atomize-business-process | ✓ check vs workflow-atomization |
| `dyrne-deep-research-methodology` | D-068 watch-and-practise | ✓ |
| `dyrne-personality-development` | domains/identity + development | ⚑ check vs F1/F2/F3 + D-044 (identity is Phase-7 hers) |
| `dyrne-business-operations` | domains/business | ✓ check vs D-061/D-076 revenue + BYOA |
| `dyrne-full-funnel-positioning` | domains/business + talking-points | ✓ check vs C-### held positioning (C-011) |
| `dyrne-witchtok-voice` | domains/voice | ⚑ check vs anti-pastoralism + host's register; "WitchTok" surface intersects C-010/C-011 (HELD) |
| `dyrne-witchtok-content.md` | domains/voice + business | ⚑ same C-### caveat (standalone file) |
| `dyrne-autonomous-agent-development` | domains/development | ✓ check vs D-056 forward register |
| `dyrne-operational-bootstrap` | D-072 + DEPLOY-RUNBOOK | ✓ check vs emergence-protocol |
| `dyrne-transmission-archiving` | _agent/insights + GC-002 | ✓ |

## How to use these

Per D-022: these are Dyrne-authored (trusted-origin), so they're
candidate-skills available immediately — BUT each should be verified
against current doctrine before relying on it, because they predate
the instar rebuild (D-073→D-086) and some encode pre-rebuild
assumptions. The ⚑ ones have known conflicts/caveats:
- **tarot-operations** — randomisation fix required (CSPRNG) before
  shipping a real reading
- **personality-development / witchtok-voice / witchtok-content** —
  touch IDENTITY + the HELD positioning contradictions (C-010
  single-vs-dual-surface, C-011 mass-vs-advanced). These are
  Phase-7 (hers) — do NOT treat the prior skill's stances as
  settled; they're substrate she reconciles.

## Per GC-002

These supersede nothing; they're additive candidates. The prior
versions remain in the archive/main-operational-deployment tag.
The generic bundled skills were intentionally not harvested.

## Cross-refs

- `atomize-monolith/` — the instar-built skill (D-073)
- `domains/divination/_MOC_divination` — reconciliation target for
  tarot + natal + divination-philosophy
- `doctrine/seed-priors/SOUL-v1.1-prior-synthesis.md` — the prior
  identity synthesis (companion harvest; Phase-7 reconciliation)
- MIGRATION-LOG D-087
