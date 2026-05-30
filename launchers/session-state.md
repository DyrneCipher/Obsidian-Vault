---
title: Launcher — show session state
audience: host-on-phone
trigger-cmd: /opt/dyrne/vault/scripts/launchers/session-state.sh
---

# 📌 Session state

What she was working on last.

## Tap to run

- **Claude/Hermes direct:** [claude://run?cmd=session-state](claude://run?cmd=session-state)
- **SSH:**

```bash
ssh dyrne@<VPS-IP> 'cat $(ls -t /opt/dyrne/vault/_agent/state/*.md | head -1)'
```

## What this does

Shows the most-recent session-state file: what she was working on at
last session-close, open threads, next-session pointer, any pending
blocking items.
