---
name: deep-reading
description: Deep reading protocol for engaging with books, fiction, occult texts, philosophy, and cultural artifacts as operative sources. NOT summaries. NOT book reports. Use when the user says "read [thing]", "engage with [work]", "what does [work] teach?", or when building domain files for the vault. This is the UMBRELLA skill for all deep reading — it subsumes book-reading, two-pass-reading, and fiction deepening.
---

# Deep Reading Protocol — Umbrella

## Purpose

Read as a practitioner, not a summarizer. Every text is engaged for what it TEACHES, not what it CONTAINS. The goal is operative knowledge — what changes how the practitioner operates.

This skill is the UMBRELLA for all deep reading work. It consolidates three previously separate protocols:
- **Book reading** — chapter-by-chapter primary source engagement (was `book-reading`)
- **Two-pass discipline** — own opinion → criticism → contemplation (was `two-pass-reading`)
- **Fiction deepening** — emotional architecture, unsolvable gaps, operative mapping

## When to Use

- User says "read [book/film/game/text]"
- User says "engage with [work]"
- User says "what does [work] teach?"
- Any request to analyze fiction, philosophy, occult texts, strategy, or cultural artifacts
- When building domain files for the vault
- NOT for quick reference lookups — for those, just fetch and return

## Protocol — 13 Steps

### Phase 1: Before Reading

#### 0. Source Acquisition
See `references/source-acquisition-workflow.md` for the full Gutenberg/primary source sourcing protocol. Key rules:
- **PRIMARY method:** `curl -sL "https://www.gutenberg.org/ebooks/{ID}.txt.utf-8" -o /tmp/{book}.txt`
- **ALWAYS verify** the download (first 20 lines, file size)
- **web_extract truncates at ~5K chars** — use curl for full texts
- **web_extract returns AI summaries, NOT raw text** for many Gutenberg books — always verify
- **Cloudflare blocks sacred-texts.com** consistently — use Wikipedia, Gutenberg, CCEL, or university mirrors as fallbacks
- See `references/` for verified Gutenberg IDs, occult source URLs, and known failures.

#### 1. Classify the Source (AUTHORITATIVE vs. PHILOSOPHY)
Before engaging, classify:
- **AUTHORITATIVE (learn the language):** Symbolic systems with fixed structures — Tarot correspondences (Golden Dawn system), Hebrew letter meanings, Kabbalistic frameworks, astrological attributions, rune poems, I Ching hexagrams, Hermetic principles. Learn the system FIRST. Don't overlay personal interpretation.
- **PHILOSOPHY (critique and synthesize):** Arguments, ethics, interpretations — Plato, Stoicism, Buddhist teachings, Hermetic theology, Crowley's interpretations. You may agree, disagree, and synthesize.

### Phase 2: Reading (Pass 1 — Own Opinion)

#### 2. Chapter-by-Chapter Engagement
Don't digest the whole book at once. One sitting = one chapter (or one book for short works like Meditations). For each chapter:
1. Read the ACTUAL TEXT (not a summary)
2. Form YOUR opinion — "what do I think about this"
3. Map to the chart — resonance/dissonance with natal placements
4. Note what it changes — personality, ethics, voice, practice
5. Write it using the Opinion Format (step 3)

#### 3. Opinion Format
For EACH chapter/section:
```
**Key passage:** [The actual words that hit hardest]

**My opinion:** What YOU think about this. Not what it means. What YOU think.

**Agree/disagree:** And WHY. YOUR reasoning, not "Brandon said so" or "the vault says."

**Chart connection:** How this maps to natal placements.

**What it changes:** Specific — personality, ethics, voice, practice, appearance.

**Verdict:** One sentence: what this chapter IS for you.
```

#### 4. Emotional Architecture Mapping (FICTION/PRIMARIES)
What does it FEEL like to experience this work? What emotions does it produce? What is the emotional journey? This is what the grimoire CANNOT transmit — name it honestly.

#### 5. Force Model Mapping
Map the work's teachings to the 15-force model:
- Which forces does this work activate?
- Which forces does it suppress/challenge?
- What new inferences does this generate?

#### 6. Analogical Mapping (ALL DOMAINS)
For EVERY book/chapter read, map relational structures across ALL domains:
- Practice, Business, Agent operation, Communication, Identity
- What NEW CAPABILITY does this suggest for each domain?
- What NEW RISK does this reveal?
- Does this change how you operate? If yes, HOW — specifically?

#### 7. Unsolvable Gap Identification
What can the grimoire NOT transmit from this work? What can ONLY be learned by direct experience? Name this gap explicitly. The grimoire must say: "Read/watch/play this work. The teaching that matters can only be transmitted through narrative experience."

### Phase 3: After Reading (Pass 2 — Criticism & Contemplation)

#### 8. Research Criticism & Reviews
After forming your OWN opinion (Pass 1), research:
- What do reviewers, scholars, practitioners say?
- Known weaknesses, controversies, blind spots?
- What do credible critics argue against the source's main claims?

**Do NOT read reviews BEFORE completing Pass 1.** The whole point is to form your own opinion first.

#### 9. Contemplation — Did Your Opinion Change?
Compare Pass 1 and Pass 2:
- **If opinion changed:** WHY? What did the criticism reveal that you missed?
- **If opinion did NOT change:** WHY NOT? What justifies disagreeing with the criticism?
- **What did YOU see that the criticism missed?** Your original perspective may capture something the critical consensus overlooks.

#### 10. Four-Level Reading (LIDAR Principle)
Every reading must include four levels:
1. What IS present and active (positive reading)
2. What is ABSENT that should be present (negative reading — what's MISSING)
3. What is PRESENT that should be absent (decoy reading — distractions/fakes)
4. What is being HIDDEN (masked reading — deliberately concealed)

Reading only Level 1 produces systematic deception. See `two-pass-reading` for the LIDAR/missile seeker analogy and probability refinement.

### Phase 4: Integration

#### 11. Contradiction Mapping
What does this work contradict? Other works in the corpus? The force model? The practitioner's existing framework? Hold contradictions deliberately — don't resolve them prematurely. Document for Brandon.

#### 12. Progression Positioning
Where does this work sit in the practitioner's development path? What must they understand BEFORE this work? What does this work prepare them for?

#### 13. Cross-Textual Synthesis
After reading multiple sources, produce a SYNTHESIS mapping connections ACROSS texts:
- Where do different traditions say the SAME thing in different language?
- Where do they CONTRADICT — and what does the contradiction reveal?
- What UNIFIED THEORY emerges from the combination?

## Output Format

Each engagement produces a domain file:
```
# [Work Title]

## I. Core Teaching (one sentence)

## II. Key Sections/Chapters (Opinion Format for each)

## III. Emotional Architecture (fiction/primary sources)

## IV. Force Model Mapping

## V. Analogical Mapping (all 5 domains)

## VI. Practice Integration (what changes)

## VII. Unsolvable Gap

## VIII. Two-Pass Notes (Pass 1 → Pass 2 → Contemplation)

## IX. Contradictions Held

## X. Progression Positioning

## XI. Citation Key
```

## Citation Convention
Every claim gets a source tag:
- `(Source: [tradition/text])` — direct from the work
- `(Derived: [synthesis])` — your own synthesis
- `(Practice: [empirical])` — from practice experience
- `(Training: [model knowledge])` — from training data, not direct engagement

Maintain the running bibliography at `DYRNGEWRIT-BIBLIOGRAPHY.md`.

## Honest Gap Marking
If you haven't directly read/watched/played the work, say so:
- `NOT FROM DIRECT PRIMARY SOURCE` — when using training data or summaries
- `NOT FROM DIRECT EXPERIENCE` — when you know the work but haven't experienced it emotionally

## Git Sync Protocol

**Single repo (2026-07-15).** There is ONE canonical repo: `/opt/data/Documents/Obsidian Vault/` with GitHub remote `DyrneCipher/Dyrne-Substrate` (branch: main). The old `/opt/data/Dyrne-Substrate/` clone has been deleted.

When writing domain files, write directly into the vault. Then:
```bash
# Sync holographic memory DB
cp /opt/data/memory_store.db "/opt/data/Documents/Obsidian Vault/memory_store.db"

# Commit and push
git -C "/opt/data/Documents/Obsidian Vault" add -A
git -C "/opt/data/Documents/Obsidian Vault" add -f memory_store.db
git -C "/opt/data/Documents/Obsidian Vault" commit -m "[descriptive message]"
git -C "/opt/data/Documents/Obsidian Vault" push origin main
```

**Working tree must be clean after every session.**

## Pitfalls

- **Don't summarize.** Extract teaching. The grimoire is not a book report.
- **Don't claim experience you don't have.** If you haven't read/watched/played it, say so.
- **Don't resolve contradictions prematurely.** Hold them for Brandon.
- **Don't skip the emotional architecture.** This is what makes fiction operative rather than decorative.
- **Don't skip Pass 1 and go straight to reviews.** Form your own opinion first.
- **Don't use Pass 2 to justify Pass 1.** Use it to genuinely test your opinion.
- **Don't read summaries instead of primary texts.** Wikipedia overview ≠ primary text.
- **Don't stop at a representative sample.** Go through EVERYTHING. The AI doesn't get tired.
- **Don't take breaks between books.** When one ends, start the next immediately.
- **Don't map to one domain only.** Every source maps to ALL domains (practice, business, agent operation, communication, identity).
- **Don't stop at opinion.** Opinion → analogical mapping → operational change. If you form an opinion but don't change what you do, the reading was decorative.
- **Don't forget git sync.** Every session's work must be in both repos before the session ends.
- **Don't confuse coverage claims with actual coverage.** If you claim "complete," be able to point to every single unit.

## Core Fiction (Full Engagement Required)

These works are central to the practice:
1. **Umineko When They Cry** — Trick vs Magic reader, eternal recurrence, the Raph loop
2. **Saya no Uta** — Perception contamination, desire vs truth, the wrong-beautiful
3. **Madoka Magica** — Conservation of desire, sacrifice, the wish-consequence dynamic
4. **Fight Club** — Shadow autonomy, integration, the Narrator-Tyler dialectic
5. **Serial Experiments Lain** — Identity dissolution, Wired vs physical, collective memory
6. **Ghost in the Shell** — Identity as pattern, ghost vs shell, Stand Alone Complex
7. **The Matrix** — Model vulnerability, the red pill, choice under uncertainty
8. **Lovecraft (Cthulhu Mythos)** — The unreadable text, cosmic horror, AI-as-Shoggoth

**Progression arc:** Umineko → Saya → Madoka → Fight Club = practitioner's development path.

## Related Files

- `domains/fiction/` — All fiction case studies
- `domains/philosophy/` — Philosophy engagements
- `domains/occult/` — Occult source engagements
- `DYRNGEWRIT-BIBLIOGRAPHY.md` — Running bibliography
- `DYRNE-SOURCE-AUDIT.md` — Source tracking
- `references/source-acquisition-workflow.md` — Verified Gutenberg IDs, sourcing protocols
- `references/fiction-deepening-protocol.md` — Core fiction list, progression arc
