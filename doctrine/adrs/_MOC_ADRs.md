---
title: _MOC_ADRs
aliases: [ADR Map of Content, Decision Archive]
created: 2026-05-20
tags: [moc, dyrne/adrs, decision-archive, cat/governance]
up: "[[domains/_MOC_atoms-index]]"
status: live
---

# ADRs — Architectural Decision Records

*Per D-071 finding (her MIGRATION-LOG D-### entries ARE ADRs already)
and D-073 atomization ratification. Going forward, new decisions get
filed as one-file-per-ADR here; historical D-001 → D-072 stay in
MIGRATION-LOG as the chronological journal (her ADR-archive-at-rest).*

## Migration policy

- **Historical decisions (D-001 → D-072):** stay in
  `doctrine/log/MIGRATION-LOG.md` as the chronological journal.
  Per GC-002 preserved; per D-073 NOT mass-split (the chronological
  log has its own value as an audit-trail-at-rest).
- **Going forward (D-073+):** dual-format. Each new ADR gets:
  - An ADR-NNNN file in this directory (per-decision atomic)
  - A D-NNN entry in MIGRATION-LOG (chronological reference,
    pointing at the ADR file)
- **Optional backfill:** she may convert specific historical
  D-### entries to ADR-NNNN files as she encounters them being
  referenced repeatedly (per [[recurrence-test]] threshold of
  ≥5 cross-refs). Per D-022 autonomous for routine; consult
  the host for major re-categorization.

## Dataview-driven views

### All ADRs by status

```dataview
TABLE status, ratifier, created
FROM "doctrine/adrs"
WHERE file.name != "_MOC_ADRs"
SORT created DESC
```

### Currently-accepted ADRs

```dataview
LIST FROM "doctrine/adrs"
WHERE status = "accepted"
SORT created DESC
```

### Superseded chain

```dataview
TABLE supersedes, "superseded-by" as "Superseded by"
FROM "doctrine/adrs"
WHERE supersedes != "" OR "superseded-by" != ""
SORT created DESC
```

## ADR conventions

- **Filename:** `ADR-NNNN-kebab-case-decision-title.md`
- **Template:** `[[doctrine/_templates/adr]]`
- **One file per decision** — atomic; append-only
- **Supersede via new ADR** — never edit in place; new ADR backlinks
  old via `supersedes:` frontmatter; old ADR's `superseded-by:`
  field gets the new ADR ID
- **D-### parity** — every new ADR also gets a MIGRATION-LOG entry
  (cross-linked) so the chronological journal stays intact

## Initial ADRs to file (when she starts)

- **ADR-0001** — Adopt LYT framework for vault organization
  (this D-073 decision itself)
- **ADR-0002** — Two-plugin Hermes integration (D-072 corollary)
- **ADR-0003** — Memory provider = dyrne-vault-memory (D-059 +
  D-072 corollary)

She may file these as the first entries — they document choices
already made. Alternatively the historical D-### references are
sufficient and these ADRs aren't required.

## Cross-refs

- [[domains/_MOC_atoms-index]]
- [[doctrine/log/MIGRATION-LOG]] — the chronological journal
- [[doctrine/_templates/adr]] — the template
- D-071 DDD validation (architectural ancestor of this discipline)
- D-073 atomization ratification

## Source

- MIGRATION-LOG `D-073` (boundary substrate-add #9, 2026-05-20)
- AWS ADR best-practices + adr.github.io
- Eric Evans' DDD blue book (per D-071)
