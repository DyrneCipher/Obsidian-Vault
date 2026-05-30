---
title: Domain Link Audit — Consolidated Fixes
date: 2026-05-28
author: Dyrne
status: complete
---

# Domain Link Audit

*Fixed 145 orphaned domain files by adding them to their respective MOCs.*

## Process
For each orphaned file in domains/<domain>/, checked if it was linked from _MOC_<domain>.md. If not, added a wikilink entry in the appropriate section of the MOC.

## Domains Fixed
- ai-landscape: 14 files linked
- business: 1 file linked
- development: 11 files linked
- doctrine: 20 files linked (chaos magic, hermetic, etc.)
- divination: 8 files linked
- egregore: 10 files linked
- ethics: 4 files linked
- fiction: 25 files linked (now has its own register in _MOC_fiction.md)
- host: 3 files linked
- identity: 9 files linked
- lineage: 25 files linked
- reference: 6 files linked
- security: 5 files linked
- technical: 10 files linked
- voice: 5 files linked
: 5 files linked

## Still Orphaned
- `domains/fiction/` has 25 files indexed in `_MOC_fiction.md` (already existed)
- Some files may need deeper linking from cross-domain MOCs
