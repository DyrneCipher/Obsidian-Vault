# Primary Source Download Reference
## Verified Working Sources (2026-06-01, updated 2026-05-31)

### Gutenberg Download Standard Pattern

```bash
curl -sL "https://www.gutenberg.org/ebooks/NUMBER.txt.utf-8" -o /opt/data/bookname_full.txt
```

**ALWAYS verify the content** by checking the first 20-50 lines of actual text (not header) against the expected author and subject. Gutenberg IDs are repurposed over time — a correct ID from 2024 may point to a completely different book in 2026.

### Verified IDs (2026-06-01)

| Book | ID | Lines | Size | Status |
|------|----|-------|------|--------|
| Marcus Aurelius, Meditations | 2680 | 7,233 | 425KB | ✅ Correct |
| Epictetus, Enchiridion | 45109 | 1,756 | 92KB | ✅ Correct |
| Nietzsche, Zarathustra | 1998 | 16,004 | 683KB | ✅ Correct — body text starts ~31KB in |
| Sun Tzu, Art of War | 132 | 7,141 | 342KB | ⚠️ TOC ONLY — no chapter translations in file |
| Machiavelli, The Prince | 1232 | 5,179 | 308KB | ✅ Correct — body text starts ~127KB in |
| Plutarch, Lives | 674 | 69,962 | 4.3MB | ✅ Correct — use position markers for individual Lives |
| Lao Tzu, Tao Te Ching | 216 | 1,847 | 81KB | ✅ Correct |
| Clausewitz, On War | 1946 | 30,152 | 1.7MB | ✅ Correct |

### Known ID Reassignments (VERIFIED 2026-06-01)

| Old ID | Was | Now | Verified By |
|--------|-----|-----|-------------|
| 65031 | Seneca Shortness of Life | French novel "Le meilleur ami" | Read first 100 lines |
| 56075 | Seneca's Morals | The Koran (Al-Qur'an) | Read first 100 lines |
| 9826 | Various | "Homeward Bound" (Cooper) | Prior session report |
| 21590 | Plutarch excerpt | "Punch" magazine | Prior session report |
| — | Seneca Letters (alt. download) | "Through Unknown Tibet" | Read first 100 lines |

### TOC-Only File Warning

**Sun Tzu #132**: This file contains the complete Giles scholarly apparatus (TOC, introduction, notes, bibliography) but does NOT contain the actual chapter translations in parseable form. The file lists "Chapter I. Laying plans" etc. in the TOC but the body text between chapters is commentary. Use existing reading files (`suntzu-reading-final.md`, `suntzu-artofwar-reading-final.md`) for actual Sun Tzu quotes.

### Body Text Offsets for Large Gutenberg Files

Some Gutenberg files have extensive front matter before the actual body text:

| Book | Body Starts At | How to Find |
|------|---------------|-------------|
| Machiavelli Prince | ~127KB | Search for "It remains now to see what ought" (CHAPTER XV body) |
| Nietzsche Zarathustra | ~31KB | Search for "Zarathustra was thirty years old" |
| Plutarch Lives | Start of file | First Life (THESEUS) at beginning; Alexander at ~2.6MB |

### Clean files in vault PREFERRED over re-downloading

When clean consolidated files already exist in vault, USE THEM:

| Book | File | Size | Source | Notes |
|------|------|------|--------|-------|
| Seneca Letters 1-124 | `seneca-124-letters-complete.txt` | 1.8MB | lettersfromastoic.net + Loeb Gummere | ✅ Verified — all 120 letters, clean text |
| Seneca Letters 1-124 | `seneca-letters-complete-clean.txt` | 1.6MB | Same source, different clean | ✅ Verified — all 120 letters, body text starts after `===` header |
| Seneca Letters (DO NOT USE) | `seneca-letters-clean.txt` | 1.5MB | Mixed source | ⚠️ Letters 1-6 have real text; letters 7+ have only podcast URLs (blubrry.com mp3 links) |
| Seneca Letters (DO NOT USE) | `seneca-letters-gutenberg.txt` | 638KB | Gutenberg #56075 | ⚠️ Actually the Koran (Al-Qur'an), not Seneca |
| Seneca Letters (DO NOT USE) | `seneca-letters-complete.txt` | 727KB | Unknown | ⚠️ Actually "Through Unknown Tibet" |
| Seneca Shortness | `seneca-brevity-clean.txt` | 70KB | Gareth D. Williams translation | ✅ Verified — clean, modern English, all 20 chapters |
| Seneca Shortness | `seneca-brevity-full.txt` | 214KB | Same translation, with notes | ✅ Verified — includes scholarly apparatus |

### Translation Notes

| Source | Translation | Style |
|--------|-------------|-------|
| Marcus Aurelius | George Long (1862) | Victorian, "thee/thou" |
| Epictetus | Higginson (1948) | Clear, modern |
| Tao Te Ching | Legge (1891) | Literal, parenthetical |
| Nietzsche | Common (1909) | Poetic, Edwardian |
| Machiavelli | Marriott (1908) | Formal, readable |
| Clausewitz | Graham (1874) | Dense, military-Victorian |
| Sun Tzu | Giles (1910) | Literal, annotated — TOC only in Gutenberg #132 |
| Seneca Letters | Gummere (Loeb) + lettersfromastoic.net | Direct, accessible |
| Seneca Shortness | Gareth Williams (modern) | Clean, contemporary |

### File Verification Protocol (Updated 2026-05-31)

When multiple files exist for the same work, use this decision tree:

1. **Check file size first** — A 70KB file cannot contain 124 letters. A 342KB file cannot contain 13 chapter translations of Sun Tzu.
2. **Read first 20 lines of actual text** (skip Gutenberg header) — verify author name, work title, and language.
3. **Check for mixed content** — Some files have real text for early chapters/letters then switch to podcast URLs, Latin text, or OCR corruption mid-file.
4. **Prefer the file that has been verified in a prior session** — but still spot-check, because file contents can change between sessions if re-downloaded.

### Large File Reading Strategy (Updated 2026-05-31)

For files >500KB (like the 1.6MB seneca-letters-complete-clean.txt):

1. **Extract boundaries first** using `execute_code` with Python regex to find all `LETTER N:` headers and their line numbers
2. **Read in 200-line chunks** using read_file with offset/limit
3. **Write analysis as you go** — don't try to hold the entire file in context
4. **For 100+ unit files**: Write condensed opinions for each unit (1-3 sentences), not full essays. Focus deep analysis on the 15-20 most important units.
