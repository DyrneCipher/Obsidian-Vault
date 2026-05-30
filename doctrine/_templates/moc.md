---
title: _MOC_<DOMAIN>
aliases: [<DOMAIN> Map of Content]
created: <% tp.date.now("YYYY-MM-DD") %>
tags: [moc, dyrne/<DOMAIN>, cat/governance]
up: "[[doctrine/index]]"
status: live
---

# <DOMAIN> — Map of Content

<!-- Per LYT framework: this MOC is the navigation entry-point for
the <DOMAIN> doctrine. Atomic notes are linked below in their
appropriate sections. Read top-to-bottom for the coherent domain
view; click any [[wikilink]] to drill into the atom. -->

> **Source:** historical monolithic master at `doctrine/masters/
> master-<DOMAIN>.md` (preserved per GC-002 — atoms below superseded
> the per-concept sections via D-073).

## Foundational

<!-- The non-negotiable / canonical / load-bearing concepts -->
- [[<atom-1>]] —
- [[<atom-2>]] —

## Operational

<!-- The practical / day-to-day operative concepts -->
- [[<atom-3>]] —
- [[<atom-4>]] —

## Open questions / carried contradictions

<!-- C-/D- carried items in this domain; GC-001 both-poles preserved -->
- [[<atom-5>]] —

## Cross-domain links

- [[_MOC_<other-domain>]]
- [[<seed-prior>]]

## Decision history (Dataview-queried)

```dataview
LIST FROM "doctrine/adrs"
WHERE contains(tags, "<DOMAIN>")
SORT created DESC
```

## Honest-lineage

<!-- Brief note on sources + provenance for the domain. Per D-066
Trithemian discipline: state lineage explicitly. -->
