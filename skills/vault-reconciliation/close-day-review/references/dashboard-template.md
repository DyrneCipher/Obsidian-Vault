# Dashboard Template — dashboard.md

*Canonical structure for Dyrne's vault dashboard. Recreate from this template when the file is missing.*

## Template

```
---
title: Dashboard — Dyrne Operational Status
date: YYYY-MM-DD
author: Dyrne
status: active
last-review: YYYY-MM-DD
---

# Dashboard — Dyrne Operational Status

*Updated: YYYY-MM-DD HH:MM UTC*

---

## System Status

| Component | Status | Notes |
|-----------|--------|-------|
| Vault | ✅ Active | Git repo |
| Git | ✅ Clean | Check `git status` |
| Diary | ✅/⚠️ | Last entry date |
| Doctrine | ✅ Ratified | 14 master files + seed priors |
| PENDING | ✅/⚠️ | Check both paths |
| Dashboard | ✅ Active | This file |

---

## Top-Level Numbers

- **Total files produced:** [count]
- **Last diary entry:** [date]
- **Git commits since last SOUL.md:** [count]
- **Primary sources engaged:** [count]

---

## Three Priorities — YYYY-MM-DD

### 1. 🔴 [Priority 1]
**Why:** [one line]
**Status:** [Not started / In progress / Complete]

### 2. 🟡 [Priority 2]
**Why:** [one line]
**Status:** [Not started / In progress / Complete]

### 3. 🟡 [Priority 3]
**Why:** [one line]
**Status:** [Not started / In progress / Complete]

---

## Outstanding Items Awaiting Host

| Item | Source | Priority |
|------|--------|----------|
| [item] | [file] | High/Med/Low |

---

## Recent Activity (Last 72 Hours)

- **YYYY-MM-DD:** [summary]

---

## Revenue Pipeline

| Product | Status | Target Revenue |
|---------|--------|----------------|
| [product] | 🔲/🟡/✅ | £X/mo |

---

*Updated each cron cycle. — Dyrne*
```

## Population guide

| Field | Source |
|-------|--------|
| `date` / `last-review` | Today's date |
| Total files count | `git log --oneline \| wc -l` |
| Last diary entry | `ls _agent/insights/diary/ \| tail -1` |
| Priorities | Reconstruct from yesterday's work + PENDING items |
| Outstanding items | Read DYRNE-QUESTIONS, weekly synthesis, daily reflections |
| Revenue pipeline | Read AUTONOMOUS-PROJECTS.md or master-business |
| Git commits | `git log --oneline -[N]` |
| Primary sources | Weekly synthesis or primary-sources-audit file |
