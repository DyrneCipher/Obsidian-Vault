---
title: Launcher — daily pulse (A loop)
audience: host-on-phone
trigger-cmd: /opt/dyrne/vault/scripts/launchers/daily-pulse.sh
---

# 🌅 Daily pulse

Trigger her A-loop daily pulse if not yet run today.

## Tap to run

- **Claude/Hermes direct:** [claude://run?cmd=daily-pulse](claude://run?cmd=daily-pulse)
- **SSH:**

```bash
ssh dyrne@<VPS-IP> '/opt/dyrne/vault/scripts/launchers/daily-pulse.sh'
```

## What this does

If today's daily-note (`_agent/insights/daily/<today>.md`) is empty
or a stub, she runs an A-loop session to fill it in: what she's
working on, what she learned, what she plans for tomorrow.
