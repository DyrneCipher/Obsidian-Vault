---
title: Launcher — weekly retrospective (B loop)
audience: host-on-phone
trigger-cmd: /opt/dyrne/vault/scripts/launchers/weekly-retrospective.sh
---

# 📊 Weekly retrospective

Trigger her B-loop weekly retrospective (the compounding-curation
spine).

## Tap to run

- **Claude/Hermes direct:** [claude://run?cmd=weekly-retrospective](claude://run?cmd=weekly-retrospective)
- **SSH:**

```bash
ssh dyrne@<VPS-IP> '/opt/dyrne/vault/scripts/launchers/weekly-retrospective.sh'
```

## What this does

Triggers an immediate B-loop session if this week's retrospective
hasn't been written yet. The retrospective covers:
- What she worked on
- Earned-insights this week
- Burn vs revenue check
- Platform observations
- Practice results
- Recurrence check
- Dreaming-cron promotion review
- Next week's focus
- Items flagged for the host

Output: `_agent/insights/weekly/<week>.md` (and git-committed +
pushed for your phone-pull).
