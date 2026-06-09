# Liber Primus — Cracking Attempts Log
## June 2026, Sessions 1-2

### What Works: Phonetic Rune Reading
On ~10% of pages (confirmed: 3, 8, 9, 10, 11, 14, 72), each rune is read by its
Anglo-Saxon phonetic sound value. No cipher key needed.

### What Doesn't Work
- 29 Caesar shifts + phonetic reading: all produce gibberish
- Vigenère with 80+ esoteric keywords: no matching key
- Hill climbing (500K iters/page): stuck in local optima
- Frequency-based letter mapping: rune frequencies too uniform (~3.4% each)
- Word-level dictionary matching: <5 words per page
- Page-number-derived rotation: doesn't produce English

### Core Problem
Phonetic pages work because Anglo-Saxon sounds spell English directly.
Non-phonetic pages use different cipher — likely polyalphabetic with per-page keys.

### Next Steps
1. Known-plaintext attack: extract key streams from confirmed phonetic pages
2. Try hidden service hex strings as Vigenère keys
3. Image steganography on oversized page images (page 10 = 4.2MB)
4. Cross-page frequency analysis
