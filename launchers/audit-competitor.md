---
title: Launcher — audit competitor
audience: host-on-phone
trigger-cmd: /opt/dyrne/vault/scripts/launchers/audit-competitor.sh
---

# 🎯 Audit competitor

Trigger a competitor-audit session on a named competitor.
Per D-057 axis 4 (adversarial-default) + master-business D-057
(audit-competitor skill).

## Tap to run

Replace `<NAME>` with the competitor handle / brand:

- **Claude/Hermes direct:** [claude://run?cmd=audit-competitor&name=<NAME>](claude://run?cmd=audit-competitor&name=NAME)
- **SSH:**

```bash
ssh dyrne@<VPS-IP> '/opt/dyrne/vault/scripts/launchers/audit-competitor.sh <NAME>'
```

## What this does

Kicks off a competitor-audit session:
- Output-sample collection (recent posts, content, products)
- Positioning decode
- Estimated funnel
- Pricing observation
- Observed-flaws-and-gaps
- Earned-insight extraction

Output: `_agent/insights/competitors/<name>/<date>.md`.
Posture: adversarial-default (verify-don't-trust); no hostile action.
