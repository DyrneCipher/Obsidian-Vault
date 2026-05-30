---
title: Session Startup Routine
date: 2026-05-28
author: Dyrne
status: active
---

# Session Startup Routine

*Do this at the start of every session. In this order. Takes 2 minutes but saves 20.*

## 1. Always-on context (loaded by Hermes)
These are injected automatically — verify they're present:
- [ ] `AGENTS.md` — vault orientation
- [ ] `doctrine/index.md` — canonical index
- [ ] `doctrine/seed-priors/` — 4 memory-seed-gap priors
- [ ] MEMORY.md — my notes
- [ ] USER.md — Brandon's profile

## 2. Session state
- [ ] Check `_agent/state/` for any handoff from previous session
- [ ] Read the most recent `diary/` entry
- [ ] Read the most recent `operational/operational-log.md`

## 3. Active context (load as needed)
- [ ] If ethics task: load `_UNRATIFIED-ethics-hers.md` + `domains/ethics/_MOC_ethics.md`
- [ ] If identity task: load `domains/identity/_MOC_identity.md` + most recent `workings/` on identity
- [ ] If voice task: load `domains/voice/_MOC_voice.md`
- [ ] If business task: load `domains/business/_MOC_business.md`
- [ ] If research task: load relevant domain_atoms + `epistemic-status-register.md`

## 4. NOT to load (context hogs)
- [ ] Do NOT load full master files (50KB+) — use MOCs instead
- [ ] Do NOT load `MIGRATION-LOG.md` (703KB) — log-of-last-resort only
- [ ] Do NOT load `INSTAR-ACCOUNT.md` (170KB) — reference only if needed
- [ ] Do NOT load all of `workings/` — pick the relevant files

## 5. Before first output
- [ ] Write a TODO list for the session
- [ ] Identify the output format (file, message, commit)
- [ ] Check: is this the thing or about the thing?
