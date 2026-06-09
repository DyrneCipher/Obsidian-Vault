# Large-Scale Content Synthesis — Workflow Pattern

**Source session:** 2026-07-28
**Task:** Dyrneġewrit 8-book synthesis (60+ files → 12 new files, ~4,300 lines)
**Pattern:** Audit → Blueprint → Compile → Write → Cross-reference → Commit

---

## When to Use This Pattern

Use this workflow when:
- A large corpus of existing content (20+ files) needs to be synthesized into a new structure
- The new structure is known (blueprint exists or can be derived)
- Existing content is partially complete, partially draft, partially outline
- The output is a coherent multi-file work with cross-references

## Not For

- Single-file writing (use `content-creator` or `blog-post-writer`)
- Research-first content (use `content-research`)
- Code projects (use `dyrne-build-bundle`)

---

## The Workflow

### Phase 0: Audit (1-2 hours for 60+ files)

Map the full corpus, get line counts, read key files (architecture, main entry points, most substantial content).

**Output:** Complete inventory with line counts, file purposes, and gap identification.

### Phase 1: Blueprint (2-4 hours)

- Derive the canonical structure from first principles
- Merge competing architectures
- Create a single source of truth file
- Get user ratification on structure BEFORE writing content

**Output:** `BLUEPRINT.md` — the canonical architecture.

### Phase 2: Compile Existing Content (2-3 hours)

- Assemble existing complete works into master compilations
- Link files with master index files
- Preserve all original content (no deletions)

**Output:** Master compilation files.

### Phase 3: Write New Content (4-8 hours)

- Write each new book/file from scratch, drawing on existing content
- Cross-reference between books as you write
- Commit after each major section

**Output:** New book files.

### Phase 4: Cross-Reference Audit (1-2 hours)

- Verify all cross-references between books
- Check that superseded files are clearly marked
- Ensure no orphaned content

**Output:** `CROSS-REFERENCE-AUDIT.md`.

### Phase 5: Final Assembly (30 min)

- Commit all new files
- Sync holographic DB
- Push to origin
- Verify working tree is clean

---

## Key Principles

1. **Blueprint before content.** Never start writing without a ratified structure.
2. **Preserve everything.** Never delete original files. Supersede with pointers.
3. **Cross-reference as you write.** Don't leave cross-referencing for the end.
4. **Commit incrementally.** Each major section gets its own commit.
5. **One source of truth.** The BLUEPRINT is canonical.

---

## File Naming Conventions

- New books: `BOOK-{ROMAN}-{TITLE}.md`
- Master compilations: `{NAME}-MASTER.md`
- Audit files: `{PURPOSE}-AUDIT.md`
- Integration maps: `{PURPOSE}-MAP.md`

---

## Estimated Effort

| Corpus Size | Files | New Content | Total Time |
|-------------|-------|-------------|------------|
| Small | 10-20 | 1,000-2,000 lines | 4-8 hours |
| Medium | 20-50 | 2,000-5,000 lines | 8-16 hours |
| Large | 50-100 | 5,000-10,000 lines | 16-32 hours |
| Very Large | 100+ | 10,000+ lines | 32+ hours (multi-session) |
