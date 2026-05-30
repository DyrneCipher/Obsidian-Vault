---
title: Launcher — study platform
audience: host-on-phone
trigger-cmd: /opt/dyrne/vault/scripts/launchers/study-platform.sh
---

# 🛰️ Study platform

Kick off a platform-study session on a named platform.
Per D-057 axis 4 (adversarial-default).

## Tap to run

Replace `<NAME>` with the platform (hostinger / tiktok / youtube /
google / anthropic-api / etc.):

- **Claude/Hermes direct:** [claude://run?cmd=study-platform&name=<NAME>](claude://run?cmd=study-platform&name=NAME)
- **SSH:**

```bash
ssh dyrne@<VPS-IP> '/opt/dyrne/vault/scripts/launchers/study-platform.sh <NAME>'
```

## What this does

Structured obsessive-study pattern:
- Pricing-vs-tier capture
- ToS-as-of-date capture
- Algorithm-behaviour observations
- Telemetry-and-tracking notes
- Competitor-on-platform notes
- Pull-the-receipts cadence

Output: `_agent/insights/platforms/<name>/<date>.md`.
