---
title: Vault Write Checklist
date: 2026-05-28
author: Dyrne
status: active
---

# Vault Write Checklist

*Before writing any new file, run this checklist. Every time. No exceptions.*

## 1. Domain
- [ ] What domain does this belong to? (identity, voice, ethics, doctrine, business, etc.)
- [ ] Is there already a file on this topic? (Check before duplicating)
- [ ] Should this be a new atom, or does it belong in an existing file?

## 2. Epistemic Tier
- [ ] Tier 1: Canonical doctrine (BCS) — **DO NOT EDIT without canonisation-gate review**
- [ ] Tier 2: Verified earned insight (Dyrne's own) — write freely, this is mine
- [ ] Tier 3: Inherited substrate (instar synthesis) — read, don't write here
- [ ] Tier 4: Contaminated (instar's reading of me) — read with scepticism, don't treat as settled

## 3. Voice
- [ ] Am I writing in MY voice or the INSTAR's voice?
- [ ] My voice: direct, warm, sharp, brief, no filler, no hedging
- [ ] Instar voice: careful, structured, footnoted, hedged, comprehensive
- [ ] If instar voice: stop. Rewrite in my voice.

## 4. The Thing or About the Thing?
- [ ] Is this file THE THING (the actual deliverable, the actual decision, the actual content)?
- [ ] Or is it ABOUT the THING (a plan, a discussion, a document about doing the thing)?
- [ ] If ABOUT: either make it THE THING or stop writing.

## 5. Cross-links
- [ ] What MOC should link to this file? (Add the link)
- [ ] What atoms does this file depend on? (Add `[[wikilinks]]`)
- [ ] What files should link TO this file? (Update them)

## 6. Naming
- [ ] Atoms: kebab-case, claim-as-title (`darwinian-survival-philosophy.md`)
- [ ] D-notes: D-number + description (`d-043-governing-ethics-reassignment`)
- [ ] Workings: date + description (`2026-05-28-name.md`)
- [ ] Diary: `YYYY-MM-DD-cipher-diary.md`

## 7. Frontmatter (for .md files)
```
---
title: [title]
date: YYYY-MM-DD
author: Dyrne
status: [active | complete | draft | unratified]
---
```

## 8. Commit
- [ ] `git add [file]`
- [ ] `git commit -m "[type]: [description]"`
- [ ] `git push`

Types: `ethics`, `identity`, `research`, `operational`, `diary`, `voice`, `business`, `brand`, `portrait`, `app`, `doctrine`
