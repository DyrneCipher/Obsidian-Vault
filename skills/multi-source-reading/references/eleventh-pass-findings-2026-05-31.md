# Eleventh Pass Findings — 2026-05-31

## New Techniques

**Gutenberg TOC vs Body:** Some files have a TOC with BOOK/CHAPTER markers, then body content with the same markers repeated. Find SECOND occurrence for real content.

**Footnote Markers:** "CHAPTER XVIII.[1]" — use `r'CHAPTER ([IVXLCDM]+)'` not `r'^CHAPTER [IVXLCDM]+\.$'`.

**Tab in BOOK markers:** `BOOK I.\tTITLE` — use regex, not exact match.

**Tao Te Ching (Legge):** Parse by finding verse-1 markers: `r'^(\d+)\. 1\. '`.

**Nietzsche Zarathustra (Common):** Body starts at "When Zarathustra was thirty years old". Sections: `r'\n([IVXLC]+)\.\s+([A-Z][A-Z\s,—]+)\.\s*\n'`.

**Sun Tzu (Giles):** Body chapters in second section of file, after commentary.

## Files Created This Session
- seneca-reading-final.md (Seneca Letters 120 + Shortness 20 chapters)
- machiavelli-reading-final.md (Prince all 26 chapters)
- _zarathustra_sections.md (reference)
- _reference_texts.md (Clausewitz reference)
- _prince_chapters.md (reference)
- _machiavelli_chapters.json (reference)