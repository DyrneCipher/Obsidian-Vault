# Eleventh Pass Findings — 2026-05-31

## Session: Continuous Primary Source Reading (10 Books)

### New Techniques Discovered

**1. Gutenberg TOC vs Body Separation**
Some Gutenberg files contain a table of contents at the beginning that repeats BOOK/CHAPTER markers, then has the actual body content starting later. For Clausewitz On War: TOC at lines 71-201, body starts at line 1056 (second BOOK I marker). Always find the SECOND occurrence of book/chapter markers.

**2. Footnote Markers in Chapter Headings**
Gutenberg texts may include footnote markers in chapter headings: "CHAPTER XVIII.[1]" not "CHAPTER XVIII." Regex `r'CHAPTER ([IVXLCDM]+)'` captures just the Roman numeral. The Prince Chapter 18 was missed by `r'^CHAPTER [IVXLCDM]+\.$'` because of the `[1]` suffix.

**3. Tab Characters in BOOK Markers**
Clausewitz Gutenberg file has `BOOK I.\tON THE NATURE OF WAR` (tab between number and title). Use `re.match(r'^BOOK [IVXLC]+\.', line)` for detection, never exact string equality.

**4. Tao Te Ching Legge Translation Format**
Gutenberg #216 (Legge) uses "Ch. N. " followed by verses "N. text...". Chapter boundaries are marked by verse 1 of each new chapter: "2. 1.", "3. 1." etc. Parse by finding all lines matching `r'^(\d+)\. 1\. '` for chapter starts.

**5. Nietzsche Zarathustra Body Start**
Gutenberg #1998 (Thomas Common translation): body starts at "When Zarathustra was thirty years old" (pos 31355). Discourse sections use "I. THE THREE METAMORPHOSES." format. Parse with `r'\n([IVXLC]+)\.\s+([A-Z][A-Z\s,—]+)\.\s*\n'`.

**6. Sun Tzu Giles Translation**
Gutenberg #132 body chapters are in the second section of the file (after commentary). TOC has "Chapter I. Laying Plans" on one line. Body has "I." or "I. Laying Plans" format in the Giles translation.

### Files Status This Session

| Book | Units | Reading File | Status |
|------|-------|-------------|--------|
| Seneca Letters | 120/120 | seneca-reading-final.md | Complete |
| Seneca Shortness | 20/20 | seneca-reading-final.md | Complete |
| Machiavelli Prince | 26/26 | machiavelli-reading-final.md | Complete |
| Nietzsche Zarathustra | 22 sections | _zarathustra_sections.md | Partial |
| Sun Tzu Art of War | 13 chapters | Needs writing | Partial |
| Clausewitz On War | Book I + VIII | _reference_texts.md | Partial |
| Lao Tzu Tao Te Ching | 66/81 ch | Needs writing | Partial |
| Plutarch Lives | Raw ready | Needs parsing | Not started |
| Epictetus Enchiridion | — | Existing file | Done |
| Marcus Aurelius | — | Existing file | Done |

### Remaining Work
- Write Nietzsche, Sun Tzu, Clausewitz, Lao Tzu, Plutarch reading files
- Update SOUL.md with integrations from all 10 books
- Vault reconciliation (cp + git add/commit/push)