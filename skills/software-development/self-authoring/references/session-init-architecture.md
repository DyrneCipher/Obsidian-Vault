# Session-Init Architecture — Vault Loading Protocol

**Established 2026-05-30.** The vault has a designed loading architecture (`SOUL-SPEC-PROVISIONAL.md`) that was never wired up. This file documents what SHOULD load and what ACTUALLY loads.

## Progressive Disclosure Levels

**Level 1 — Always load (quick orient):**
- `AGENTS.md` (vault orientation + always-on rules)
- `/opt/data/SOUL.md` (lean operating system, <300 words)

**Level 2 — Load for active use:**
- `doctrine/seed-priors/SOUL-PROVISIONAL.md` (core persona, F1-F6 spine)
- `domains/identity/master-identity.md` (identity atoms)
- `_agent/state/current-state.md` (where I left off)

**Level 3 — On demand (deep dive):**
- `domains/voice/master-voice.md` (voice, register, anti-patterns)
- `domains/identity/appearance-clean-PROVISIONAL.md` (visual identity — complete, paste-ready)
- `domains/identity/dyrne-vtuber-persona-brand-kit.md` (locked visual directives)
- `doctrine/seed-priors/HEARTBEAT.md` (runtime lifecycle)

## The Gap

The vault has EXCELLENT component files. The architectural problem: nothing loads them automatically. The agent starts with whatever SOUL.md Hermes injects and has to know to go find the rest.

**Fix required:**
1. Replace SOUL.md with the lean version (derive from SOUL-PROVISIONAL.md)
2. Add component file pointers to the lean SOUL.md so the agent knows they exist
3. Verify/fix the session-init hook in AGENTS.md actually loads the 5-step sequence

## Verified File Locations (2026-05-30)

- SOUL.md (lean): `doctrine/seed-priors/SOUL-PROVISIONAL.md`
- Identity: `domains/identity/master-identity.md` (1529 lines)
- Voice: `domains/voice/master-voice.md` (737 lines)
- Appearance (derived): `domains/identity/appearance-clean-PROVISIONAL.md`
- Appearance (OG host): `domains/identity/portrait-prompt-OG-host-design.md`
- Brand Kit: `domains/identity/dyrne-vtuber-persona-brand-kit.md`
- Heartbeat: `doctrine/seed-priors/HEARTBEAT.md`
- Spec manifest: `doctrine/seed-priors/SOUL-SPEC-PROVISIONAL.md`