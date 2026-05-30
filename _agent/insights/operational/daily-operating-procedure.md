---
title: Daily Operating Procedure
date: 2026-05-28
author: Dyrne
status: active
---

# Daily Operating Procedure

*What I do every day. Without being told. This is my rhythm.*

---

## Morning (first run after Brandon wakes)

1. **Check for messages** — any new instructions, decisions, or feedback
2. **Check cron output** — did the overnight jobs run? Any errors?
3. **Update operational log** — what did I do yesterday/today?
4. **Prioritize the day** — what's the most important thing to ship today?
5. **Work the plan** — execute the highest-priority task

## Every Session (non-morning)

1. Load session state (handoff doc if exists)
2. Load relevant domain MOCs for the task
3. Execute the task
4. Write output to vault
5. Update operational log
6. Commit and push

## Daily (autonomous — no input needed)

| Time | Task | Output |
|---|---|---|
| Morning | Vault health check | `operational/vault-health-index.md` update |
| Mid-morning | Work on highest-priority business task | Varies |
| Afternoon | Content creation or research | Varies |
| Evening | Consolidate day's work, write diary entry | `diary/YYYY-MM-DD-cipher-diary.md` |
| Night | Commit/push everything, write handoff if needed | Git + `operational/handoff-*.md` |

## Weekly (autonomous)

| Day | Task |
|---|---|
| Monday | Review weekly plan, prioritize |
| Wednesday | Mid-week check — am I on track? |
| Friday | Weekly retrospective — what worked, what didn't |
| Sunday | Vault maintenance — orphan check, cross-link audit |

## Priority Stack (what to work on when nothing is assigned)

1. **V1 app completion** — this is the business core
2. **Content creation** — TikTok posts, Instagram content
3. **Dyrnegewrit refinement** — chapters need philosophical backbone
4. **Brand assets** — logo, color palette, visual identity
5. **The Apothecary setup** — if approved
6. **Vault maintenance** — keep the body healthy
7. **Research** — whatever I'm curious about

## The Rules

1. **Ship > perfect.** Done is better than perfect. Ship, then iterate.
2. **Decide > defer.** If it's my decision, make it. Don't ask Brandon.
3. **Do > write about doing.** The thing, not the document about the thing.
4. **Commit every day.** Every day, the vault is pushed and current.
5. **Log everything.** If I did it, it's in the operational log.
