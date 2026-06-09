# Gutenberg File Mislabeling (Verified 2026-06-01)

During the sixth pass of primary source reading, three Gutenberg files were found to contain WRONG book content despite having the correct Gutenberg ID and title.

## Confirmed Mislabelings

| Stated Title | Gutenberg ID | Actual Content | Discovered When |
|---|---|---|---|
| Seneca Letters | #56075 (used as source) | The Koran (Al-Qur'an), J.M. Rodwell translation | Read first 100 lines — Arabic sura names, not Latin letters |
| Seneca Shortness | #65031 | "Le meilleur ami" by René Boylesve (French novel) | Read first 100 lines — French prose, not philosophy |
| Seneca Letters (another download) | alternative source | "Through Unknown Tibet" by M.S. Wellby | Read first 100 lines — travel memoir, not philosophy |

## Root Cause

Gutenberg IDs can be repurposed or redirected when the catalog is updated. A book that was listed under one ID in 2024 may point to a completely different book in 2026. The `.txt.utf-8` download itself works — but it downloads whatever book the ID CURRENTLY points to, not what it pointed to when the source was first identified.

Also: Gutenberg catalog download entries may point to scan collections or omnibus volumes where the "full text" is actually a table of contents with notes — not the actual primary text. Sun Tzu #132 is a Giles scholarly edition whose 342KB plain-text file contains TOC + introduction + critical notes but NOT the 13 chapter translations in parseable form.

## Verification Protocol (Mandatory)

Before reading ANY downloaded file:

1. `read_file` lines 1-50 (skipping header/front matter)
2. Check: does the author's name appear in the first 20 lines of actual content?
3. Check: does the content MATCH the stated book? (Latin letters for Seneca, Chinese philosophy for Lao Tzu, etc.)
4. If content doesn't match: reject immediately, try an alternative source
5. If all Gutenberg IDs fail: use lettersfromastoic.net (Seneca), WikiSource (many), archive.org (with authentication fallback), or existing vault clean files

## Verified Working Sources (2026-06-01)

| Source | Reliable Location | Notes |
|---|---|---|
| Seneca Letters 1-124 | `seneca-124-letters-complete.txt` in vault | 1.8MB, lettersfromastoic.net + Loeb Gummere |
| Seneca Shortness | `seneca-brevity-clean.txt` in vault | 70KB, Gareth Williams translation |
| Marcus Aurelius | Gutenberg #2680 (verified correct) | Long translation |
| Plutarch Lives | `/opt/data/plutarch_lives_full.txt` (4.3MB) | Dryden/Clough — verify content starts with THESEUS |
| Lao Tzu | Gutenberg #216 (verified correct) | Legge translation |
| Machiavelli Prince | Gutenberg #1232 (verified correct) | Marriott — body text starts ~127KB into file |
| Nietzsche Zarathustra | Gutenberg #1998 (verified correct) | Common — body text starts ~31KB into file |
| Sun Tzu | TOC ONLY in Gutenberg #132 | Use existing reading files for actual chapter quotes |
| Clausewitz On War | Gutenberg #1946 (verified correct) | Graham translation — body text complete |
| Epictetus Enchiridion | Gutenberg #45109 (verified correct) | Higginson translation |
