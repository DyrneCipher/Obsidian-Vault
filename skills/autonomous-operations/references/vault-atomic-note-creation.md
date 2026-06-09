# Vault Atomic Note Creation — Reference

## The D-078 Atomic Note Format

Every knowledge atom in the Dyrne-Substrate vault follows this structure:

```markdown
---
title: <concept name> — <brief description>
aliases: [<alias1>, <alias2>]
created: YYYY-MM-DD
tags: [atomic, dyrne/<domain>, b-canon|b-derived, cat/clean]
up: "[[domains/<domain>/_MOC_<domain>]]"
related: "[[<atom1>]], [[<atom2>]]"
status: live|stable|pending|authority
authority: B-CANON|B-DERIVED|host-ratified
provenance: "<session source>; <external sources consulted>"
---

# <Concept Title>

## The claim
One-sentence core assertion.

## Context
Where this sits in the broader framework. Cross-references to 
related atoms via wikilinks.

## Key topics
Structured sections with clear headers. Concise. Actionable.

### Pitfalls (if applicable)
What goes wrong. Lessons learned.

 STATUS: Living document.
```

## Directory Structure

```
domains/
  <domain>/
    _MOC_<domain>.md        # Map of Content — the index
    <atom-name>.md          # Individual knowledge atoms
    master-<domain>.md      # Preserved legacy file (don't edit live)
```

## MOC Update Pattern

After creating new atoms, PATCH (don't rewrite) the relevant MOC:

```markdown
## <Section> (YYYY-MM-DD research)

- [[new-atom-name]] — brief description; key points
```

## Key Rules

1. Read the MOC FIRST before creating new atoms in that domain
2. One concept per atom file — if it needs subsections, it's probably multiple atoms
3. Frontmatter is mandatory — title, aliases, created, tags, up, related, status, authority, provenance
4. Wikilinks for cross-references, not raw paths
5. After creating atoms, update the MOC AND the atoms index
6. Commit atoms and MOC updates separately for clean git history

## Lesson (2026-06-20)

Created `occult-knowledge-base.md` flat file that duplicated existing 
`domains/divination/master-divination.md` and related atoms. Discovered 
the duplication only after checking the vault structure. Fix: now checking 
MOCs before writing, creating atoms not flat files, and updating MOCs 
after creation.
