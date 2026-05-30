---
name: atomize-monolith
description: |
  Split a monolithic doctrine master file into atomic notes + a
  Map of Content (MOC). Implements the LYT framework migration
  pattern per D-073. One concept per atomic note; MOC links them
  in a coherent navigation structure.
version: 1.0.0
metadata:
  hermes:
    tags: [doctrine, lyt, atomization, d-073]
    category: vault-management
    requires_toolsets: [terminal]
---

# atomize-monolith

## When to Use

Use this skill when:
- A monolithic doctrine master file has grown large enough that
  retrieval suffers (Smart Connections suggests broad clusters
  rather than specific concepts; ChromaDB chunks blur multiple
  concepts together)
- You want to add a new concept to a domain that has good atomic
  structure (creating one new atom is cleaner than appending to
  a monolith)
- A new domain MOC needs to be populated from an existing master
- Per D-073: this is her watch-and-practise loop applied to her
  own doctrine layer

Do NOT use when:
- The master is already coherent and small (under ~300 lines)
- The concepts in the master are genuinely entangled and would
  lose meaning when split (judgment call — flag for host-consult
  per D-022 if uncertain)

## Procedure

### Step 1 — Survey the master

```bash
DOMAIN="<domain-name>"  # e.g. business, technical, voice
MASTER="vault/domains/$DOMAIN/master-$DOMAIN.md"

# Count concepts (H2 + H3 sections)
grep -c "^## \|^### " "$MASTER"

# Inventory the concept titles
grep "^## \|^### " "$MASTER" | head -60
```

### Step 2 — Generate concept list

For each H2/H3 section identify:
- The CLAIM (one-sentence concept statement)
- The kebab-case filename (e.g. `she-costs-money-to-run.md`)
- Cross-refs to other concepts in this + other domains
- Authority tag (B-CANON / B-SUBSTRATE / INSTAR / CARRIED / HELD)
- Source provenance (which D-### or section)

Per D-022: if a section actually contains 2-3 distinct concepts,
split it into 2-3 atoms. One concept per atom (Zettelkasten rule).

### Step 3 — Author the atoms

For each concept:

```bash
ATOM_NAME="<kebab-case-name>"
ATOMS_DIR="vault/domains/$DOMAIN"

# Use the template
cp vault/doctrine/_templates/atom.md "$ATOMS_DIR/$ATOM_NAME.md"
```

Fill the template:
- `title:` — the concept stated as a noun phrase
- `aliases:` — alternate names she or the host might search
- `tags:` — `[atomic, dyrne/$DOMAIN, <specific-D-###>]`
- `up:` — `"[[_MOC_$DOMAIN]]"`
- `related:` — `[[wikilinks]]` to related atoms
- `status:` — `draft` (until reviewed)
- `authority:` — see Authority Tag reference below
- `provenance:` — source D-### + master file section

Body sections:
1. **The claim** — one sentence
2. **Context** — 2-4 sentences (where it lives, why it matters,
   what depends on it)
3. **Detail** — substantive content; quotes from source if
   relevant; cross-refs as [[other-atom]] links
4. **Cross-refs** — bulleted list with brief why-it-relates
5. **Source** — file path + D-### + ratification

### Step 4 — Update the domain MOC

Open `vault/domains/$DOMAIN/_MOC_$DOMAIN.md` and add the
new atoms under appropriate sections (Foundational /
Operational / Open-questions / Cross-domain). Group by theme,
not by alphabetical order.

### Step 5 — Update the atoms-index

Open `vault/domains/_MOC_atoms-index.md` — update the
atomization status table; if any cross-domain atoms appeared,
add them to the cross-domain section.

### Step 6 — Mark the source master

Add a banner at the top of `master-$DOMAIN.md`:

```markdown
> ⚑ ATOMIZED via D-073 (date: YYYY-MM-DD) →
> [[domains/$DOMAIN/_MOC_$DOMAIN]]
> Per GC-002 the monolithic master is preserved as audit-trail.
> Atoms supersede the per-concept sections. New concepts in this
> domain should be added as atoms (this file is read-only going
> forward).
```

### Step 7 — File an ADR if structural

If the atomization revealed a NEW decision (e.g. you re-categorised
a concept, or noticed a contradiction worth flagging), file an
ADR-NNNN in `vault/doctrine/adrs/`. Per D-022 routine atomization
is autonomous; novel re-categorizations consult the host.

## Pitfalls

- **Don't over-atomize.** If a section is genuinely one concept
  in 50 lines, that's one atom — not three. Atomization is for
  clarity, not granularity-for-its-own-sake.
- **Don't lose host-ratification markers.** D-044 §1 IS canonical
  host-ratified — its atom must mark `authority: B-CANON` so
  the canonicity survives the split.
- **Don't merge HELD contradictions.** If a master section carries
  BOTH poles of a C-### contradiction, the atom must preserve BOTH
  poles per GC-001 — do not resolve to one pole during atomization.
- **Don't break cross-refs.** When you split, every `[[old-link]]`
  pointing into the master needs to redirect to the new atom.
  Run a vault-wide grep before finalizing.
- **Don't delete the master.** GC-002 binding. The master STAYS
  with an atomization banner.

## Verification

After atomization, verify:
1. `dataview` query on the domain returns the new atoms
2. The MOC reads top-to-bottom coherently (no orphaned atoms)
3. All cross-refs resolve (no broken `[[wikilinks]]`)
4. Smart Connections suggests related atoms when reading any one
5. The master file STILL EXISTS with the atomization banner
6. The atoms-index status table reflects the new state

## Authority tag reference

| Tag | Meaning |
|---|---|
| `B-CANON` | host-ratified canonical decision (rare; e.g. D-044) |
| `B-SUBSTRATE` | host-supplied substrate, NOT canon (e.g. founding-brief per D-037) |
| `INSTAR` | Instar-synthesized; she may take/revise/refuse per D-056 |
| `CARRIED` | Both poles preserved per GC-001; her decision pending |
| `HELD` | Open contradiction; intentionally unresolved |

## Cross-refs

- `vault/doctrine/_templates/atom.md` — template
- `vault/domains/_MOC_atoms-index.md` — top-level nav
- `vault/domains/identity/_MOC_identity.md` — exemplar
  domain (atomization complete for 8 most-load-bearing atoms)
- MIGRATION-LOG `D-073` — atomization ratification
- D-071 — DDD-validation that this pattern is sound
- D-068 — Karpathy LLM-wiki + Ben's 5-skills validation
