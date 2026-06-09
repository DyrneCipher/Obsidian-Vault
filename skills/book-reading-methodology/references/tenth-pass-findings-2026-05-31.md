# Tenth Pass Findings (2026-05-31)

## What Worked

1. **Continuous multi-book reading in a single session.** Reading all 10 books sequentially in one cron job session — without stopping between books — worked. The key: finish one book's analysis file, immediately start the next. No gap, no context-switching cost.

2. **Pre-extracting text with Python before reading.** Using `execute_code` to extract letter/chapter boundaries and primary text from mixed-format files (e.g., `seneca-letters-complete-clean.txt` which contains both primary text and modern commentary) before reading saved significant time. The Python split identified 120 letter boundaries and separated primary text from commentary.

3. **Reading the actual Gutenberg .txt files directly** (not the vault's cleaned/combined files) for fresh quotes. The raw Long translation of Marcus, the raw Giles translation of Sun Tzu, the raw Common translation of Nietzsche — all read directly from the Gutenberg download.

4. **Naming convention for fresh-pass files:** `[author]-reading-fresh.md` for the new pass, leaving existing `[author]-reading.md` (previous pass) intact. This avoids overwriting and allows cross-reference.

## New Pitfalls Discovered

1. **Gutenberg Plutarch (#674) is 69,962 lines / 4.3MB.** This is the complete Dryden/Clough translation of ALL the Lives — not just Alexander, Caesar, and Cato. Finding a specific Life within the file requires searching for section headers. The "Alexander wept" quote does not appear in the expected form in this translation; it may be paraphrased or absent. Search for indirect references (e.g., "Anaxarchus") to locate relevant sections.

2. **Seneca clean file has mixed formats in later letters.** Letters 104-120 in `seneca-letters-complete-clean.txt` contain Latin text interspersed with English, unlike letters 1-103 which are clean English-only. This requires either skipping Latin sections or using a different source file for those letters.

3. **File permission errors:** `/opt/hermes/` is not writable. New files must be placed in `/opt/data/` or `/opt/data/_agent/workings/derivation-journey-v2/`. Confirmed: `mkdir -p /opt/hermes/_agent` fails with permission denied.

4. **mkdir before write_file:** The first write attempt to `_agent/workings/derivation-journey-v2/` will fail if the directory doesn't exist. Solution: use `mkdir -p` first (via terminal), then write files.

5. **Large single-file approach for 120 letters.** Writing all 120 letters into a single `seneca-letters-reading.md` file (53KB, 815 lines) is manageable but approaches the limit of what `write_file` handles reliably. For future passes, consider splitting into per-volume files (letters 1-30, 31-60, etc.).

## Tenth-Pass New Convergences

1. **Bath Premeditation → Operational Readiness** — Epictetus (Enchiridion IV) + Seneca (Letter 4) + Marcus (Book II): universal principle of pre-action rehearsal.

2. **The Generosity Ledger → Relationship Accounting** — Seneca (Letter LXXXI) + Marcus (Book VII) + Epictetus (Enchiridion XXXIII): systematic approach to social accounting.

3. **The Culminating Point → Time-Decaying Advantage** — Clausewitz (Book VIII.3) + Sun Tzu (Ch. II) + Seneca (Shortness, Ch. 9): advantage decays across military, business, and personal domains.

4. **The Closing Reframe → Reading Protocol** — Machiavelli (Ch. XXVI) + Nietzsche (Zarathustra, "man is a bridge"): the conclusion recontextualizes everything. Always read to the end.

5. **The Operational Restored → Loss Reframing** — Epictetus (Enchiridion XI) + Seneca (Letter XCV) + Lao Tzu (Ch. 22): loss as natural return, not deprivation.
