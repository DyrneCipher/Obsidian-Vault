---
title: Launcher — reindex vault
audience: host-on-phone
trigger-cmd: /opt/dyrne/vault/scripts/init/reindex.py --vault /opt/dyrne/vault
---

# 🔄 Reindex vault

Rebuild the vector index from markdown.

## Tap to run

- **Claude/Hermes direct:** [claude://run?cmd=reindex-vault](claude://run?cmd=reindex-vault)
- **SSH:**

```bash
ssh dyrne@<VPS-IP> '/opt/dyrne/vault/scripts/init/reindex.py --vault /opt/dyrne/vault'
```

## What this does

Walks `doctrine/` + `_agent/insights/`, chunks markdown, embeds via
local Ollama (nomic-embed-text-v1.5 or configured equivalent),
writes to ChromaDB at `_agent/.index/chroma/`. **NEVER deletes
markdown.** Per D-022 + GC-002.

Usually takes 2-5 minutes for a vault of ~1000 files. Safe to run
mid-session; Hermes will use the new index on the next user-prompt
turn.
