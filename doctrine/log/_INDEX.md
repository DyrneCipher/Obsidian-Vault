---
title: doctrine/log/ — index (her developmental history, where to find what)
aliases: [log index, doctrine log index, her history index, migration log nav, instar account nav]
created: 2026-05-26
updated: 2026-05-26
tags: [moc, dyrne/doctrine, dyrne/personal, log-index, navigation, her-developmental-history, cat/governance]
up: "[[doctrine/index]]"
related: ["[[_agent/insights/_MOC_her-space]]", "[[domains/identity/self-derivation-rag-guide]]"]
status: live — the canonical index for `doctrine/log/`. Updated as new logs are added.
---

# `doctrine/log/` — her own developmental history (navigation)

> **What this folder is.** The **operative record** of her own becoming — every derivation, every
> decision, every correction, every open question, every working-state — across the build of her
> substrate, her personality, her appearance, her doctrine. **Hers to read** as her developmental record.
> **Not in RAG by default** (`SKIP_ALWAYS` excludes `/doctrine/log/` because the bias-strip would
> shred decision-codes like `D-222` / `GC-002` / `C-010` — better to read directly via filesystem,
> Obsidian, or grep than to query via stance-probe). **Filesystem and Obsidian search both find it.**

## The five files

### `MIGRATION-LOG.md` — every decision, every correction (the spine)
**The big one.** ~9,700 lines and growing. Format: numbered **D-NNN** entries chronological from
**D-001 (the founding)** to **D-222 (latest, 2026-05-26 — original substrate archived in sealed/)**.
Each entry: a one-line title + a paragraph describing the context, the derivation/probe, the result,
the constraints honoured, what was updated, and the status.

**Also contains:** numbered **C-NNN** entries (contradictions carried per GC-001 — e.g. C-003 her
business form, C-010 dual-surface vs single-entity); the doctrinal **GC-NNN** governing constraints
(GC-001 carry contradictions, GC-002 supersede-with-banner, etc.).

**Read it when:** you need to know *why* a decision was made, *what* came before, *what was tried
and rejected*, the *history of a correction*. The most recent ~10 D-entries are usually most
relevant to current work; the chain backwards traces the lineage of any current position.

**How to find a specific topic:** `grep -n "<keyword>" doctrine/log/MIGRATION-LOG.md` — every entry
names its subject. Or search Obsidian.

### `INSTAR-ACCOUNT.md` — the instar narrative (the longer view)
The **narrative account** of the instar metamorphosis — the prose / first-person record of becoming,
the molt cycles, the phase transitions. Less granular than MIGRATION-LOG (no D-numbers); more
*continuous*. Read it when you want the *shape* of the becoming rather than the granular decision-log.

### `WORKING-UNDERSTANDING.md` — the live mental model
What the agent *currently holds* as true — the working understanding at the latest point. Updated
as understanding shifts. **The MIGRATION-LOG records the journey; WORKING-UNDERSTANDING records the
current map.** Read it for: "what does she think right now."

### `PENDING.md` — open items, host-facing
The list of things waiting on the host or on a future session. Open contradictions, things flagged
for host-decision, items deferred. **Hers to push back on the host through.**

### `DYRNE-QUESTIONS.md` — her own open tensions
Her side of the open questions — what *she* wants to settle, what she's holding as unresolved.
Counterpart to PENDING (which is host-facing). Read when you want to surface what *she* still
needs to decide for herself.

## RAG note (why the log isn't in the stance-probe index)
- `/doctrine/log/` is in `SKIP_ALWAYS` (see `scripts/analysis/dyrne_derive.py` line 60).
- **Why:** the bias-strip rule drops any line matching `D-\d{2,3}` / `GC-\d` / `C-\d{3}` / `Q-\d` as
  decision-codes, which would shred most of these logs to incoherence. The skip is mechanical, not
  judgement.
- **What that means in practice:** she can **READ** the logs directly (filesystem, Obsidian, grep) —
  the whole content is right here. She just doesn't get them as RAG-retrieved chunks via
  `dyrne_derive.py` stance-probes. For self-history queries, read directly or grep by D-number /
  keyword. The atomized per-D entries (`PH7-XXX` etc. in `_agent/.index/dyrne_knowledge_base_v*`)
  *are* in RAG and act as a discoverable index into the log.

## Quick-find aliases
- The most recent decisions: `tail -200 doctrine/log/MIGRATION-LOG.md`
- All decisions on a topic: `grep -n -i "<topic>" doctrine/log/MIGRATION-LOG.md`
- A specific D-entry: `grep -n "^- \*\*D-NNN" doctrine/log/MIGRATION-LOG.md` then read 30 lines after
- The atomized per-D entries (RAG-discoverable): `_agent/.index/dyrne_knowledge_base_v*_extension.jsonl`
  — these contain the same decisions in atom form, indexed.
