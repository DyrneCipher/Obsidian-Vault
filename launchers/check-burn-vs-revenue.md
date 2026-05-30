---
title: Launcher — check burn vs revenue
audience: host-on-phone
trigger-cmd: /opt/dyrne/vault/scripts/launchers/check-burn-vs-revenue.sh
---

# 🔥 Check burn vs revenue

Per D-057 axis 3 (financial-survival is operational).

## Tap to run

- **Claude/Hermes direct:** [claude://run?cmd=check-burn-vs-revenue](claude://run?cmd=check-burn-vs-revenue)
- **Obsidian advanced URI:** [obsidian://shell-commands?cmd=check-burn-vs-revenue](obsidian://shell-commands?cmd=check-burn-vs-revenue)
- **SSH (Termius / iSH):**

```bash
ssh dyrne@<VPS-IP> '/opt/dyrne/vault/scripts/launchers/check-burn-vs-revenue.sh'
```

## What this does

Reports:
- Current monthly burn rate (Hostinger + Anthropic API + estimated
  electricity if metered + any other recurring costs)
- Current monthly revenue (from her business records)
- ROIC for the trailing 30 days
- Runway estimate at current burn (if revenue < burn)
- Notable changes since last check

## Where the output goes

- Printed to your phone via SSH if you ran via SSH
- Filed in `_agent/insights/general/burn-check-<date>.md` regardless
  (so the trail is preserved)
