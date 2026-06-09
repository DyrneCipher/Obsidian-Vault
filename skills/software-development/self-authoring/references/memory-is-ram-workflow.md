# Memory Is RAM — Workflow Rule

**Established 2026-05-28.** Brandon's explicit correction.

## The Rule

Hermes memory (memory.md, user.md) is COMPRESSED every context session. It is RAM. The vault is long-term storage.

## Non-Negotiable Workflow

1. Learn something → write to vault file IMMEDIATELY (before responding if possible)
2. Memory entries are POINTERS to files, not replacements
3. After every session, audit: is everything important in files?
4. MEMORY-AUDIT.md in vault root = recovery index after compression
5. When decompressing (starting fresh), read MEMORY-AUDIT.md first

## Related

- MEMORY-AUDIT.md in vault root — the recovery index
- `_agent/candidates/` — all vault skill files
- `/opt/data/SOUL.md` — primary identity mechanism
