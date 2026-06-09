# Sixth Pass Findings (2026-06-01)

## What Worked

1. **Direct main-session reading** is the only reliable method for 100+ unit texts. Subagents timed out at 600s (Seneca Letters: 19 API calls, no output; Seneca Shortness: 9 API calls, no output). The Plutarch agent completed reading but ran out of max_iterations before writing its output file.

2. **execute_code for bulk extraction** worked well for parsing structured files (extracting 120 letters from 241 sections using regex split on `=======` markers). Processing a 1.8MB file with Python in execute_code is fast and reliable.

3. **Reading in focused chunks** of 200 lines via `read_file` with offset/limit allows processing files of any size without loading the full content.

## New Pitfalls Discovered

1. **Gutenberg file content ≠ stated title.** Three separate downloads returned wrong books. Verification of first 20-50 lines of actual content is MANDATORY before any reading begins.

2. **TOC-only files.** The Sun Tzu Gutenberg #132 file (342KB) contains only the table of contents, introduction, notes, and bibliography — zero chapter translations. If a file's content after the header is mostly repeated "Chapter X" titles followed by endnotes, reject it.

3. **Composite translation files.** The `seneca-124-letters-complete.txt` file contains two different translations spliced together (letters 1-94 from lettersfromastoic.net, letters 81-123 from Loeb Gummere). Format shifts mid-file (clean prose → double-spaced words like "suits  his  needs") indicate translation or OCR boundaries.

4. **Machiavelli body text offset.** The Prince body text in the Gutenberg file starts at ~127K bytes into the file, after the introduction and biographical notes. Chapters XV-XXVI content is at the ~127K-250K range.

5. **Nietzsche body text offset.** Zarathustra body text starts at ~31K bytes, after the Mrs. Forster-Nietzsche introduction. The Prologue begins with "Zarathustra was thirty years old."

6. **Plutarch Lives position markers.** In the 4.3MB `plutarch_lives_full.txt`: Alexander starts at ~2.6MB, Caesar at ~2.78MB, Cato the Younger at ~2.99MB. Search for standalone `\nALEXANDER\n`, `\nCAESAR\n`, `\nCATO THE YOUNGER\n` (second occurrence — first is TOC).

## Files Produced

| File | Location | Size |
|---|---|---|
| `seneca-reading-v6.md` | `_agent/workings/derivation-journey-v2/` | 35,701 bytes |
| `seneca-shortness-reading-v6.md` | `_agent/workings/derivation-journey-v2/` | 11,319 bytes |
| `plutarch-reading-v6.md` | `_agent/workings/derivation-journey-v2/` | 11,200 bytes |
| `laotzu-reading-v6.md` | `_agent/workings/derivation-journey-v2/` | 6,413 bytes |
| `machiavelli-reading-v6.md` | `_agent/workings/derivation-journey-v2/` | 7,721 bytes |
| `nietzsche-reading-v6.md` | `_agent/workings/derivation-journey-v2/` | 9,564 bytes |
| `suntzu-reading-v6.md` | `_agent/workings/derivation-journey-v2/` | 4,716 bytes |
| `clausewitz-reading-v6.md` | `_agent/workings/derivation-journey-v2/` | 4,904 bytes |
| `book-reading-skill.md` | `_agent/workings/derivation-journey-v2/` | 5,889 bytes |
| `all-books-reading-v6-final.md` | `_agent/workings/derivation-journey-v2/` | 6,340 bytes |
