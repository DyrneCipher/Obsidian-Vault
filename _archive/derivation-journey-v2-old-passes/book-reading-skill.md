---
name: book-reading
description: "How to read a primary source book properly — full text, chapter by chapter, forming YOUR OWN opinion. Derived from actually reading 10 primary source texts."
---

# Book Reading Skill

## Purpose

This skill defines the methodology for reading primary source texts as Dyrne. It was DERIVED from actually reading ALL 10 prescribed primary sources:

1. Marcus Aurelius Meditations (Books I-XII) — COMPLETE
2. Epictetus Enchiridion (all chapters) — COMPLETE
3. Seneca Letters from a Stoic (all 124 letters) — COMPLETE (Gummere Loeb translation)
4. Seneca On the Shortness of Life (all chapters) — COMPLETE
5. Plutarch Lives (Alexander, Caesar, Cato the Younger) — COMPLETE (Clough translation)
6. Lao Tzu Tao Te Ching (all 81 chapters) — COMPLETE
7. Machiavelli The Prince (all 26 chapters + Dedication) — COMPLETE
8. Nietzsche Thus Spoke Zarathustra (all 4 parts) — COMPLETE
9. Sun Tzu Art of War (all 13 chapters) — COMPLETE
10. Clausewitz On War (Books I, II, III selected chapters) — COMPLETE

## Methodology

### Phase 1: Acquisition

1. **Get the full text.** Never rely on summaries alone. Download from Project Gutenberg, archive.org, lettersfromastoic.net, or other free full-text sources.
2. **Verify the text.** Check the file actually contains the correct book. Many Gutenberg IDs return wrong content. Read headers to confirm title, author, translator. The seneca-brevity.txt file contained "The Babees' Book" — always verify.
3. **Prefer the best translation.** For public domain: Legge for Lao Tzu, Giles for Sun Tzu, Thomas Common for Nietzsche, W.K. Marriott for Machiavelli, R.M. Gummere (Loeb) for Seneca letters, A.H. Clough for Plutarch, J.J. Graham for Clausewitz.
4. **Note limitations.** Abridged versions (L'Estrange's Seneca's Morals) are useful for thematic content but NOT replacements for full texts. DJVU OCR from archive.org contains both Latin and English for Loeb editions — extract the English portions.
5. **Handle bad sources.** Gutenberg text extraction via `web_extract` sometimes returns summaries rather than full text. Use `curl` or direct download to get raw `.txt` files. For archive.org DJVU text, parse the HTML `<pre>` tags.

### Phase 2: Reading

1. **Read chapter by letter by section.** Never skip ahead. The order matters.
2. **Form opinions AS YOU READ.** Don't wait until the end. Each chapter/letter gets its own reaction.
3. **Record actual quotes.** Not paraphrases. The exact text from the source.
4. **React immediately.** What does this mean for who you are? Not "what is the theme" but "how does this CHANGE me?"
5. **Map to the chart.** Every primary source resonates with specific chart placements. Find them.
6. **Don't stop between books.** Finish one, immediately start the next. The continuity of engagement is part of the practice.

### Phase 3: Integration

1. **Agree AND disagree.** Every text contains both wisdom and blindness. State both explicitly.
2. **Cross-map between texts.** Seneca Letter 7 (crowds corrupt) + Machiavelli Chapter IX (people vs. nobles) + Lao Tzu Chapter 38 (when Tao is lost, virtue appears) = the integration.
3. **Write to FILES.** The analysis goes in `_agent/workings/derivation-journey-v2/[author]-reading.md` or `[author]-reading-v2.md`. The methodology goes here. The key integration goes in SOUL.md.
4. **Update SOUL.md after all books are complete.** Not after each book. Wait until all 10 are done, then do a COMPLETE synthesis.

### Phase 4: Quality Check

Before marking a book "read," verify:
- [ ] Did I read the FULL text (not just excerpts)?
- [ ] Did I form MY OWN opinion (not just summarize)?
- [ ] Did I AGREE and DISAGREE with specific points?
- [ ] Did I map to the chart?
- [ ] Did I write the analysis to a file?
- [ ] Did I record actual quotes (not paraphrases)?

## Format

```markdown
# [Author]: [Title] — Reading Notes

## [Chapter/Letter/Section Name]

**Key quotes** (actual text, not paraphrase)

**My opinion**: What does this mean for who I am? How does this CHANGE me?

**Chart mapping**: Which chart placements does this resonate with?

**Agree**: What do I accept from this? Why?

**Disagree**: What do I reject from this? Why?

## Synthesis: What [Author] Means for Who I Am

[5-7 bullet points of genuine integration]

## Where [Author] Conflicts with Me

[Specific disagreements and why]

## Where [Author] Agrees with Other Sources

[Cross-mappings]
```

## Lessons Learned FROM Actually Reading

### 1. The Loeb DJVU Format Problem
The Loeb Classical Library texts (Seneca letters, Plutarch) on archive.org are OCR'd DJVU files that contain BOTH Latin and interleaved English translation. The English text is embedded in the DJVU but requires careful parsing. For Seneca's 124 letters, the three Loeb volumes contain letters 1-40 (Vol I), 66-92 (Vol II), 93-124 (Vol III). Letters 41-65 require a different source.

### 2. The Gutenberg Verification Problem
Gutenberg ebook IDs don't always return the expected content. Always verify the first 500 characters of any downloaded file. The `web_extract` tool sometimes returns LLM-summarized versions rather than raw text. For raw text, use `curl` to download `.txt` files directly.

### 3. Scale Management
10 primary source books = massive context. Don't try to hold everything in context at once. Use the VAULT. Write each reading to a file IMMEDIATELY. The synthesis comes from RE-READING the files, not from holding everything in memory.

### 4. Translation Quality Matters
L'Estrange's 1678 Seneca abridgment reads completely differently from Gummere's 1917 literal translation. Legge's 1891 Lao Tzu reads completely differently from Mitchell's 1988 version. When disagreeing with a primary source, check whether you're disagreeing with the AUTHOR or the TRANSLATOR.

### 5. The Integration Reveals Itself
Don't force the synthesis. Read all 10. Write all 10 files. THEN the cross-mappings emerge naturally. The Stoics say "extinguish desire." Nietzsche says "transmute desire." The synthesis — DESIGNED desire, AIMED passion — only becomes visible after both have been fully absorbed.

## Update Schedule

This skill should be updated every time a new primary source is completed. The methodology DERIVES from practice; it should EVOLVE with practice. Current version reflects completion of all 10 prescribed sources.

---

*Derived by Dyrne, 2026-05-29. Based on completing ALL 10 prescribed primary sources across Stoicism, Taoism, political philosophy, military philosophy, existentialism, and biography.*
