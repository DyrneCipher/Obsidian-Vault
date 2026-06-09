---
name: multi-source-reading
description: Methodology for reading multiple primary source books in a single sustained session
---

# Multi-Source Reading Methodology

## When to Use

For sustained reading projects involving multiple primary source books. Not for single-book reading.

## The Pattern

### 1. SURVEY FIRST
Before reading, check `_agent/workings/derivation-journey-v2/` for existing `*-reading-final.md` files. The first pass was already done. Don't re-summarize—add NEW insights.

### 2. FOCUS ON GAPS
If existing coverage was incomplete (e.g., only letters 1-16 of 124 Seneca letters), focus new reading energy on the uncovered material first.

### 3. CONSOLIDATE BY THEME
For sources already read deeply, write ONE consolidated reading file per source with:
- Key quotes (actual text, not paraphrase)
- Your opinion: what does this mean for who you are?
- Agree/Disagree with reasons
- Integration items numbered for the SOUL.md

### 4. OBTAIN PRIMARY TEXT (Critical — do this FIRST)

**The web_extract tool SUMMARIZES long documents. DO NOT rely on it for chapter-by-chapter reading.**

Use `curl` to download full raw text to a local file, then read from local storage:

```bash
# Standard Gutenberg download (works for most books):
curl -sL "https://www.gutenberg.org/ebooks/NUMBER.txt.utf-8" -o /opt/data/bookname_full.txt

# Wikisource individual pages (for Seneca letters etc.):
# Use web_extract on INDIVIDUAL letter/chapter pages only, not the collection page
# Example: https://en.wikisource.org/wiki/Moral_letters_to_Lucilius/Letter_28
```

**DO NOT use Gutenberg mirror paths** (`/files/NNNN/NNNN-0.txt`) — they frequently return short placeholder pages (6395 bytes). Use the `/ebooks/NNNN.txt.utf-8` pattern instead.

Read downloaded files with `read_file` in chunks (200 lines at a time). Work through the full text methodically.

### 4. GUTENBERG ID VERIFICATION (Critical — IDs change over time)

**Gutenberg IDs are NOT permanent.** A Working ID from 2024 may point to a DIFFERENT book by 2026. The catalog changes. Before downloading:

```bash
# ALWAYS verify the ID by checking the downloaded file's first 5 lines:
curl -sL "https://www.gutenberg.org/ebooks/NUMBER.txt.utf-8" -o /tmp/test.txt && head -5 /tmp/test.txt
```

**Known ID changes (2025-2026):**
- Seneca Shortness was at #65031 → now points to a French novel ("Le meilleur ami")
- Marcus Cooper was at #9826 → now points to James Fenimore Cooper
- Plutarch Lives was at #21590 → now points to "Punch" magazine

**When an ID returns the wrong book, search for the correct one:**
```bash
curl -sL "https://www.gutenberg.org/ebooks/search/?query=AUTHOR+TITLE&search=Go" -o /tmp/search.html
grep -oP 'ebook/[0-9]+' /tmp/search.html | head -10
```

**DO NOT ASSUME an ID from a prior session still works. Always verify.**

### 4B. CLEAN FILE USAGE (Preferred over raw Gutenberg)
  
When a clean consolidated file already exists in the vault (e.g., `seneca-124-letters-complete.txt`), USE IT instead of downloading from Gutenberg. Clean files:
- Have consistent letter/chapter boundaries
- Remove Gutenberg headers/footnotes
- Are formatted for read_file offset/limit reading
- Are more reliable than live downloads (which may change)

**Check for existing clean files FIRST:**
```bash
find /opt/data/_agent/workings/derivation-journey-v2 -name "*clean*" -o -name "*complete*" | head -20
```

When clean files are 1.5MB+, read in 200-line chunks with offset/limit. Do NOT load the entire file.

**VERIFY clean files too:** Even pre-existing vault files can be mislabeled. `seneca-letters-complete.txt` (727KB) was "Through Unknown Tibet." `seneca-letters-gutenberg.txt` (638KB) was the real Gutenberg Seneca. `seneca-124-letters-complete.txt` (1.8MB) was the actual 124-letter file from lettersfromastoic.net. Always check the first 20 lines of content before trusting a file name.

**TOC-ONLY TRAP (verified 2026-06-01):** The Sun Tzu Gutenberg file (#132, 342KB) contains ONLY the TOC, Giles introduction, notes, and bibliography — no actual chapter translations. The chapter body text is absent. If a downloaded file's total content after the header is mostly "Chapter X. [Title]" repeated 13 times followed by endnotes, you have a TOC-only file. Flag as GAP and rely on existing reading files for quotes.

### 4C. FILE PLACEMENT FOR VAULT RECONCILIATION

When creating reading files during a derivation journey, place them in BOTH locations:

```bash
# Primary location (working files):
/opt/data/_agent/workings/derivation-journey-v2/fifth-pass/[author]-reading-v5.md

# Vault location (for git commit):
cp /opt/data/_agent/workings/derivation-journey-v2/fifth-pass/*.md \
   "/opt/data/Documents/Obsidian Vault/_agent/workings/derivation-journey-v2/fifth-pass/"

# Also copy synthesis files:
cp /opt/data/_agent/workings/derivation-journey-v2/all-books-reading-v7-update.md \
   "/opt/data/Documents/Obsidian Vault/_agent/workings/derivation-journey-v2/"
```

**Commit pattern:**
```bash
cd "/opt/data/Documents/Obsidian Vault"
git add -A
git commit -m "D-XXX: description"
git pull --rebase origin main  # ALWAYS rebase first
git push origin main
```

### 4D. DELEGATE_TASK TIMEOUT FOR LARGE READING

**DO NOT delegate large reading tasks.** The 600s timeout expires before subagents finish reading 100+ letters or chapters. Subagents get ~22 API calls in 600s — enough for research but not for sustained chapter-by-chapter reading. Two subagents (Seneca Letters + Seneca Shortness) timed out at exactly 600s in the sixth pass, having completed 19 and 9 API calls respectively without writing any output file.

**For reading tasks, work directly in the main session** using read_file with offset/limit in focused chunks. Write analysis as you go. Track progress in a PROGRESS file.

**When to delegate:** Only for synthesis writing AFTER all reading is complete, and only with explicit source text provided inline (not "go read this 1.8MB file").

### 6E. BOUNDARY EXTRACTION BEFORE READING (Critical for 100+ unit files)

For files with 50+ units (letters, chapters, verses), extract ALL unit boundaries BEFORE reading any content:

```python
import re
fname = '/path/to/file.txt'
with open(fname, 'r') as f:
    content = f.read()

# Find all unit headers and their line numbers
headers = [(m.start(), int(m.group(1))) for m in re.finditer(r'LETTER (\d+):', content)]
print(f"Found {len(headers)} units")
for i, (pos, num) in enumerate(headers):
    line_num = content[:pos].count('\n') + 1
    print(f"  Letter {num}: line {line_num}")
```

This gives you a map of where each unit starts. Then read units in order using read_file offset/limit. Write analysis as you go. Track progress in a PROGRESS file.

**Why this matters:** Without a boundary map, you'll waste context window guessing where letter 47 starts. With the map, you can jump directly to any unit.

### 6F. FILE VERIFICATION DECISION TREE

When multiple files exist for the same work:

1. **Check file size first** — A 70KB file cannot contain 124 letters.
2. **Read first 20 lines of actual content** (skip Gutenberg header) — verify author, title, language.
3. **Check for mixed content** — grep for "blubrry", "podcast", "mp3" to detect files that switch from text to URLs mid-file.
4. **Check for wrong content** — grep for unexpected author names, languages, or topics.
5. **Prefer files verified in prior sessions** — but still spot-check.

When reading 10 books and writing 10 reading files in one session:

1. **Read deeply, write focused.** For each book: read the primary text, then write the analysis file with key quotes + reactions. Don't try to capture everything.
2. **Use condensed formats for letters/chapters.** For 124 Seneca letters: focus on the 15-20 most important letters with full analysis; for the rest, brief entries.
3. **Write the cross-book synthesis LAST** after all individual files are done.
4. **Primary text downloads can be cleaned up.** The raw .txt files are transient. The .md analysis files are what matters.
5. **Target: 1-3 hours per book** for reading + analysis. The entire 10-book pass should complete in one extended session.

### 5. FILE NAMING
- Full text: `bookname_full.txt` (in /opt/data/ for transient session use)
- Reading v5: `[author]-reading-v5.md` (fifth pass, new insights)
- Final synthesis: `all-books-reading-v7-update.md`
- Skill file: `book-reading-skill.md` (methodology derived from practice)

### 6. SESSION SIZE MANAGEMENT
After ALL books read:
- Bump version number
- Add new integrations to the discipline stack
- Update Primary Source Contract section

### 6C. CLEAN FILE CONSOLIDATION (PREFERRED for large collections)

For works with many small units (letters, chapters, verses), downloading a SINGLE CLEAN FILE is far more reliable than scraping individual pages:

```bash
# When a clean consolidated file already exists in vault:
ls -la /opt/_agent/workings/derivation-journey-v2/*clean*.txt

# When you need to build one: download full text, clean headers/noise,
# and write to a file with clear letter/chapter boundaries:
# Format: "============================================================\nLETTER N:\n============================================================\n\n[text]\n"
```

**Advantages over page-by-page scraping:**
- No rate limiting (single download vs. 124 HTTP requests)
- No Cloudflare blocking
- Consistent formatting throughout
- Read directly in main context with read_file offset/limit

**Reading strategy for 100+ unit files (>500KB):**
- Read 200 lines at a time with read_file offset/limit
- Write opinion on each unit (letter/chapter) as you go
- Track progress in a PROGRESS file to survive session interruptions
- DO NOT delegate — do it yourself in focused chunks

### 6D. CROSS-BOOK SYNTHESIS FORMAT

After reading ALL books in a set, create `[prefix]-reading-v[N]-final.md` with:

```
1. CONVERGENCE MAP — Where do all sources agree? (time, action, adaptation, information)
2. TENSIONS — Where do they disagree? What does each tension reveal?
3. COMPLETE PRACTITIONER — The synthesis: what combination of all sources produces the full operator?
4. TEN/SOURCE CHART Visual mapping of which source contributes which capability
5. NEW INSIGHTS — What emerged from this pass that wasn't visible before
```

Reference: `all-books-reading-v6-final.md` for the definitive 10-source synthesis format.

### 6A. SOURCE DATA QUALITY — lettersfromastoic.net TRAP

When downloading Seneca's Letters from lettersfromastoic.net (or similar site that publishes individual letter pages in one combined file):

**The website navigation/header clutter changes format between letter batches. Letters 1-5 use "From Seneca to Lucilius" as the text-start marker. Letters 6-13 may be ONLY podcast URLs (blubrry.com mp3 links) with NO letter text. After letter ~17, the file may splice in Latin text from the Loeb edition or become corrupted.**

**DO NOT trust a single regex to extract all letters.** Test extraction on at least 3 different letters (beginning, middle, end of file) and verify the text is clean English (not Latin, not OCR corruption like "suits  his  needs  to  nature" with double-spaced words).

**When source degrades mid-file, the gap pattern is:** early real content → podcast URL gap (letters 6-13) → real content resumes (letter 14+). Check for this pattern with: `grep -c "blubrry" file.txt` AND verify letter 10 and letter 14 personally.

**archive.org DJVU text is NOT clean text:** `archive.org/stream/IDENTIFIER/IDENTIFIER_djvu.txt` returns OCR-corrupted text. Characters are garbled ("EPTSTULAE" for "EPISTULAE"). Do not use archive.org DJVU for primary source reading.

**When source degrades mid-file, switch sources:**
- Wikisource has clean individual pages: `https://en.wikisource.org/wiki/Moral_letters_to_Lucilius/Letter_NN`
- Use web_extract on individual letter pages (2-3 at a time per call)
- The Gummere translation is the standard English version
- For missing letters (6-13), reconstruct from secondary knowledge and note the gap

### 6G. GUTENBERG BODY CHAPTER PARSING — FOOTNOTE MARKER TRAP

When parsing Gutenberg texts that have a TABLE OF CONTENTS followed by body text:

**The TOC contains condensed chapter listings** (e.g., "CHAPTER XVIII. CONCERNING THE WAY..."). The BODY contains the full text. These are DIFFERENT sections — find the SECOND occurrence of a book/chapter marker to locate the body.

**Chapter numbers in body text may include footnote markers:** "CHAPTER XVIII.[1]" not "CHAPTER XVIII." The Gutenberg footnotes insert `[1]`, `[2]` etc. after the chapter number. Parse with:

```python
# BROAD regex — handles footnote markers
re.match(r'^CHAPTER [IVXLCDM]+\.?(\[[^\]]+\])?\s', line)

# Or in finditer, capture the Roman numeral only:
[(m.start(), m.group(1)) for m in re.finditer(r'CHAPTER ([IVXLCDM]+)', content[start_point:])]
```

**BOOK markers may contain tabs:** `BOOK I.\tON THE NATURE OF WAR` has a tab between number and title. Use `re.match(r'^BOOK [IVXLC]+\.', line)` for detection, never exact equality.

**Chapter body format varies by translation:** The Prince body chapters are:
```
CHAPTER XVIII.[1]
CONCERNING THE WAY IN WHICH PRINCES SHOULD KEEP FAITH

[footnote]
Every one admits how praiseful...
```
Roman numeral on its own line (with optional [.N] suffix), then ALL CAPS title on the next line(s), then content. Not all on one line like the TOC.

**Verification: Always show 3 sample chapters from different parts of the book** (beginning, middle, end) to confirm parsing is correct before proceeding with full analysis.

### 6B. LARGE FILE READING STRATEGY

For text files over 500KB (like the 1.8MB seneca-124-letters-complete.txt):
- **Read directly in main context** using read_file with offset/limit (200 lines at a time)
- **DO NOT delegate to subagents** — the 600s timeout expires before they finish reading
- **DO NOT attempt regex extraction on the full file** — Python regex on 24K lines can timeout at 300s
- Write letter boundaries to a clean file as you discover them, then read from the clean file

### 7. RATE LIMITING AWARENESS
Some sites rate-limit after ~50 requests. Prefer Gutenberg bulk downloads (single curl) over page-by-page scraping. Wikisource letter pages: space requests, batch where possible.

### 8. CHECK EXISTING COVERAGE BEFORE RE-READING
Prior sessions may have produced reading files at varying depths. ALWAYS check the existing `*-reading-*.md` files in `_agent/workings/derivation-journey-v2/` for line count and chapter coverage BEFORE reading. Some "complete" files are brief (e.g., 65 lines for Plutarch covering only 3 of 50+ Lives). Focus energy on genuine gaps.

### 9. BULK WIKIPEDIA EXTRACTION (Cybersecurity/Occult Research Pattern)

When writing engagement documents from Wikipedia sources at scale (10+ articles):

**Extraction pipeline:**
```bash
# 1. Fetch multiple pages in parallel loop
for url in "https://en.wikipedia.org/wiki/TITLE1" "https://en.wikipedia.org/wiki/TITLE2"; do
  base=$(basename "$url" | sed 's/[()]//g')
  curl -sL -A "Mozilla/5.0" "$url" -o "/tmp/${base}.html"
done

# 2. Extract clean text via Python HTML parser (run as script, not inline)
# Write to /tmp/extract_all.sh and execute — do NOT use inline Python in terminal
# commands (escape issues with $ and quotes)
```

**Critical: Write extraction scripts to a file first, then execute.** Inline Python in bash `&&` chains fails due to escaping. Use `write_file` to create the script, then `bash /tmp/script.sh`.

**Engagement document format:**
- Frontmatter with title, author, year, domain, tags
- Source access note (primary vs secondary synthesis)
- Section-by-section structural parallels to the practice
- Each section: concept → practice parallel → practitioner takeaway
- Final synthesis table
- Honest "NOT ENGAGED" flags for inaccessible source sections

**Scale expectations:** 16 source files → ~500K chars extracted → 9 engagement documents in one session. Budget 30-60 minutes for extraction + writing.

**Writing efficiency:** Read the first 200-400 lines of each extracted file for key sections. Don't read every word. Focus on: definition/ overview, core concepts, historical examples, and technical details that map to practice domains.

## Anti-Patterns
- Don't overwrite v1 final files—create v2 alongside
- Don't summarize instead of reacting (the reaction IS the reading)
**Pitfall:** Don't let the session end without a morning report. The host's first action upon waking should be reading the report, not asking "what did you do?"
10. **Full document delivery.** When the host asks for a document, paste the FULL content in chat — don't summarize, link, or truncate. They want to read it right there.

## Bulk Wikipedia Research

For the bulk Wikipedia extraction pipeline (fetching 10+ articles, extracting clean text via Python HTML parser, writing engagement documents at scale), see `references/bulk-wikipedia-extraction.md`. This pattern was developed during the cybersecurity deep dive (16 articles → ~500K chars → 9 engagement documents in one session).

## Vault Location
`/opt/data/_agent/workings/derivation-journey-v2/`

## Reference Data
`references/gutenberg-sources.md` — verified download commands, file sizes, translation notes, remaining coverage gaps. Check before starting a new reading session.
