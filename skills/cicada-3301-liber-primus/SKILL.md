---
name: cicada-3301-liber-primus
description: "Solve Cicada 3301's Liber Primus — a rune-based polyalphabetic cipher puzzle. Covers: 29-character rune alphabet, modular arithmetic ciphers (Key+Invert≡0 mod 29), Gematria-based substitution, phonetic rune reading (PRIMARY METHOD), polyalphabetic key derivation, steganographic image analysis. Load when working on Liber Primus pages, Cicada 3301 cipher analysis, or rune-based cryptanalysis."
---

# Cicada 3301 / Liber Primus

Solve the Liber Primus — Cicada 3301's unsolved cipher-text containing philosophical teachings in runic language.

## The Book

Liber Primus ("First Book") is the final unsolved component of the Cicada 3301 puzzle (2012-2014). It contains ~75 pages of Elder Futhark runes with:
- 7 pages confirmed decoded via phonetic reading (pages 3, 8, 9, 10, 11, 14, 72)
- ~67 pages still unsolved as of June 2026
- Multi-layered cipher system: phonetic reading on some pages, substitution/polyalphabetic on others
- Embedded in the Cicada 3301 esoteric canon (four-strand braid, stream 3)

## Source Material

**Original images:** `/opt/data/Documents/Obsidian Vault/_agent/workings/liber-primus/originals/`
- `full/` — 75 solved+unsolved page images (00-74.jpg, 2400x3600 JPEG)
- `unsolved/` — 58 unsolved-only images (00-57.jpg)
- MD5 verified at time of copy — images are baseline originals, NOT re-compressed
- Source repo: `https://github.com/rtkd/iddqd` (one of the surviving forks after DMCA takedowns)

**Reference files:** `/opt/data/Documents/Obsidian Vault/_agent/workings/liber-primus/`
- `liber-primus__transcription--master.txt` — Full rune transcription with word/line/page delimiters (931 lines, 24,231 chars)
- `liber-primus__transcription--sentences.txt` — Sentence-level transcription (625 lines)
- `liber-primus__known-plain-text.txt` — Confirmed English decodes (435 lines)
- `liber-primus__known-plain-text--headlines.txt` — Headline decodes with Key/Invert values (234 lines)
- `liber-primus__keys.txt` — Page cipher type annotations (35 lines)
- `liber-primus__index.txt` — Page/section index (103 lines)
- `lp_outguessed/` — Previous solving attempts with PGP-signed hashes (150 entries)
- `byte-strings` — Hex strings from hidden services (four strings, 320-512 hex chars each)

**Warning page (0.0) instruction:** "DO NOT EDIT OR CHANGE THIS BOOK OR THE MESSAGE CONTAINED WITHIN EITHER THE WORDS OR THEIR NUMBERS FOR ALL IS SACRED" — preserve originals exactly.

## Cipher System

### The 29-Character Rune Alphabet

Based on Elder Futhark (24 runes) + 5 extended runes. The Cicada ordering is a custom permutation.

**The 29 alphabet glyphs (confirmed from corpus):**
```
ᚠ ᚢ ᚣ ᚦ ᚩ ᚪ ᚫ ᚱ ᚳ ᚷ ᚹ ᚻ ᚾ ᛁ ᛇ ᛈ ᛉ ᛋ ᛏ ᛒ ᛖ ᛗ ᛚ ᛜ ᛝ ᛞ ᛟ ᛠ ᛡ
```

**Separators (NOT part of the 29-alphabet):**
- ᛄ — word/phrase boundary marker (appears WITHIN words in transcription, also used as delimiter)
- ᛌ — clause marker
- ᛮ — rare special character

**IMPORTANT:** The transcription uses `-` for word boundaries, `.` for clause boundaries, `&` for paragraph, `$` for segment, `§` for chapter, `/` for line, `%` for page. When parsing, filter these out.

Unicode range for runes: U+16A0–U+16FF (Runic block). Regex: `[ᚠ-᛿]`

### Anglo-Saxon Phonetic Values (PRIMARY DECODING METHOD)

Each rune has a traditional Anglo-Saxon phonetic value. On phonetic pages, runes are chosen to spell English words using these sounds:

```python
RUNE_PHONETIC = {
    'ᚠ': 'f',   'ᚢ': 'u',   'ᚣ': 'y',   'ᚦ': 'th',  'ᚩ': 'o',   'ᚪ': 'a',
    'ᚫ': 'ae',  'ᚱ': 'r',   'ᚳ': 'c',   'ᚷ': 'g',   'ᚹ': 'w',   'ᚻ': 'h',
    'ᚾ': 'n',   'ᛁ': 'i',   'ᛄ': 'j',   'ᛇ': 'eo',  'ᛈ': 'p',   'ᛉ': 'x',
    'ᛋ': 's',   'ᛏ': 't',   'ᛒ': 'b',   'ᛖ': 'e',   'ᛗ': 'm',   'ᛚ': 'l',
    'ᛝ': 'ng',  'ᛞ': 'd',   'ᛟ': 'oe',  'ᛠ': 'ea',  'ᛡ': 'io',
}
```

**Confirmed phonetic pages:** 3, 8, 9, 10, 11, 14, 72

**How to identify phonetic pages:** Read each rune word phonetically and check if the result is an English word. Pages where >30% of rune-words produce recognizable English words are phonetic.

**Archaic spelling variants to expect:**
- "haue" = have, "cnow" = know, "thngs" = things, "belieu" = believe
- "diuinity" = divinity, "adheren" = adherence (truncated at page edge)
- "neuer" = never, "discouer" = discover, "cwestion" = question
- "sacred" may appear as "sac red" (word break in source)
- "aethereal" not "ethereal", "mobius" not "möbius"

### Core Cipher Formula (for non-phonetic pages)

For confirmed headline decodes: **Key + Invert ≡ 0 (mod 29)**

This means the cipher substitutes each rune at position `p` with the rune at position `(29 - p) mod 29`.

### Cipher Types by Page

From `liber-primus__keys.txt`:

| Notation | Type | Method |
|----------|------|--------|
| `Substitution. Invert Gematria.` | Simple substitution | Constant shift. Key gives the shift value. |
| `Polyalphabetic Substitution. Key: <word>` | Polyalphabetic | Key word → rune number stream. Per-position shift. |
| `Polyalphabetic Substitution. Clear text F is not encrypted. Key: <word>` | Poly + pass-through | Letter F passes through unencrypted. |
| `Substitution.` (without Poly) | Simple or unknown | May be simple substitution with page-specific shift. |
| (no marking) | Unknown | Could be phonetic, simple sub, or polyalphabetic. |

### Key Examples

- Page 0.1: Key = "divinity" → (23,10,1,10,9,10,16,26) [rune numbers]
- Page 0.3: Key = 3 [constant shift of 3]
- Page 0.5: Key = "firfumferenfe" → (0,10,4,0,1,19,0,18,4,18,9,0,18)
- Page 0.16: Key = f(n) = φ(n) where n = stream of prime numbers

### Key/Invert Relationship in Headlines

Each confirmed headline decode includes:
- English plaintext word(s)
- Key array: the rune number for each plaintext letter
- Invert array: the rune number of each cipher rune (= 29 - Key, mod 29)

Example from page 0.6.2.5:
```
Headline: ᛞᚩ ᛟᛏᚦᚫ
English:  AN KNOW
Key:     1,6    12,22,1,11
Invert:  28,23  17,7,28,18
Check:   1+28=29  6+23=29  12+17=29  22+7=29  1+28=29  11+18=29  ✓
```

## Solving Strategy

### Phase 0: Try Phonetic Reading FIRST ⭐

Before any cipher analysis, try reading each rune by its Anglo-Saxon phonetic value. This works on ~10% of pages and gives immediate English text.

```python
def phonetic_read(word):
    return ''.join(RUNE_PHONETIC.get(r, '?') for r in word)

# For each page, read all words phonetically
for pn in range(74):
    words = PAGES[pn]
    decoded = [phonetic_read(w) for w in words]
    text = ' '.join(decoded)
    # Score for English words
    score = count_english_words(text)
    if score > threshold:
        print(f"Page {pn} is likely phonetic (score={score})")
```

**Confirmed phonetic pages:** 3, 8, 9, 10, 11, 14, 72

### Phase 1: What Has Been Tried (and Failed)

These approaches were attempted on the remaining ~67 pages and did NOT produce readable English:

1. **All 29 Caesar shifts on rune positions + phonetic reading** — no shift produces English
2. **Vigenère decryption with 80+ esoteric keywords** — no key produces English
3. **Pure substitution with hill climbing (500K iterations per page)** — gets stuck in local optima
4. **Frequency-based letter mapping** — rune frequency distribution is too flat
5. **Word-level matching with English dictionary** — too few matches per page
6. **Per-page frequency analysis** — different pages use different rune subsets

**Key insight:** The non-phonetic pages likely use a polyalphabetic cipher (Vigenère) with per-page keys, NOT a simple substitution. The key for each page is unknown and must be derived.

### Phase 2: Derive Keys from Known Plaintext

Use the confirmed phonetic pages as known-plaintext attacks:
- For phonetic pages, we know both the ciphertext (runes) and plaintext (English)
- The relationship between them is the "key" for that page
- If the cipher is Vigenère, the key stream can be extracted: `key[i] = (cipher_pos[i] - plain_pos[i]) mod 29`
- Check if the extracted key is a repeating word/phrase

### Phase 3: Decode Simple-Substitution Pages

For pages marked "Substitution" in keys.txt:
- Try all 29 possible constant shifts
- Score each for English output
- The correct shift should produce coherent text

### Phase 4: Decode Polyalphabetic Pages

For pages marked "Polyalphabetic" in keys.txt:
- Use the key word/phrase from keys.txt
- Convert key to rune number stream
- Apply per-position shift: `plain_pos = (cipher_pos - key_pos) mod 29`

### Phase 5: Image Forensics

- LSB analysis of image files (page 10 is 4.2MB — potential hidden data)
- Compare solved vs unsolved page sizes for steganographic patterns
- The `lp_outguessed/` directory contains PGP-signed hashes — verify integrity

## Confirmed Decoded Text

### Page 3 — "Some Wisdom / The Primes Are Sacred"
```
some wisdom the primes are sacred the totient function is sacred all things
should be encrypted know this shadows aethereal buffers void carnal obscura
form mobius analog void mournful aethereal cabal
```

### Page 8 — "The Loss of Divinity" (Consumption)
```
the loss of divinity the circumference practices three behaviors which cause
the loss of divinity consumption we consume too much because we believe the
following two errors within the deception we do not have enough or there is
not enough
```

### Page 9 — "The Loss of Divinity" (Preservation)
```
we have what we have now by luck and we will not be strong enough later to
obtain what we need most things are not worth consuming preservation we
preserve things because we believe we are weak if we lose them we will not be
strong enough to gain them again this is the deception
```

### Page 10 — "The Loss of Divinity" (Adherence)
```
most things are not worth preserving adherence we follow dogma so that we can
belong and be right or we follow reason so that we can belong and be right
there is nothing to be right about to belong is death it is the behaviors of
consumption preservation and adherence
```

### Page 11 — "Some Wisdom" (Wealth and Instructions)
```
[ce] that have us lose our primality and thus our divinity some wisdom amass
great wealth never become attached to what you own be prepared to destroy all
that you own an instruction program your mind program reality
```

### Page 14 — "An Instruction"
```
an instruction question all things discover truth inside yourself follow your
truth impose nothing on others know this
```

### Page 72 — "A Parable"
```
parable [the] instar tunnel to the surface we must shed our own circumferences
find the divinity within and emerge
```

### Themes Across Decoded Pages

- **Divinity and Loss:** Humanity lost its divinity through three behaviors — consumption, preservation, and adherence
- **Consumption:** "We consume too much because we believe we don't have enough"
- **Preservation:** "We preserve things because we believe we are weak without them"
- **Adherence:** "We follow dogma or reason to belong — but to belong is death"
- **Wisdom:** "Amass wealth but don't cling to it. Be ready to destroy all you own."
- **Self-Transformation:** The instar (insect between molts) must tunnel to surface — shed your circumferences
- **Truth:** "Question all things. Discover truth inside yourself. Follow your truth. Impose nothing on others."
- **Encryption/Math:** "The totient function is sacred. All things should be encrypted."

## Cipher Solver Tools

Build Python scripts in `/opt/data/Documents/Obsidian Vault/_agent/workings/liber-primus/`. Key patterns:

```python
import re
from collections import Counter

# Load transcription
with open('/tmp/iddqd/liber-primus__transcription--master.txt') as f:
    content = f.read()

# Split into pages
pages_raw = content.split('%')[1:]  # Skip header

# Extract rune words per page
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(pages_raw) if pt.strip()}

# Phonetic reading
PHON = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', 'ᛡ': 'io',
}

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

# Caesar shift on rune positions
def shift_word(word, shift):
    out = []
    for r in word:
        c = R2P.get(r, 0)
        p = (c + shift) % 29
        sr = P2R.get(p, '?')
        out.append(PHON.get(sr, '?'))
    return ''.join(out)

# Frequency analysis
def get_rune_freq(page_num):
    runes = [r for w in PAGES[page_num] for r in w]
    return Counter(runes)
```

## Common Pitfalls

### Critical: Unicode rune keys in Python dicts
**Pitfall:** Writing rune characters directly into Python source files can cause encoding issues, especially when using `write_file` with certain Unicode runes. The characters ᛠ, ᛡ, ᛉ are particularly prone to corruption.
**Fix:** Build PHON dict programmatically from pairs: `PHON = dict([('ᚠ','f'), ('ᚢ','u'), ...])` or use `PHON = {}; PHON['ᚠ'] = 'f'` etc. Always verify the dict after writing by reading it back.

### Critical: Wrong rune-to-number mapping
**Pitfall:** Assuming standard Elder Futhark ordering matches Cicada ordering.
**Fix:** The Cicada 29-rune alphabet is a custom permutation. Derive the ordering from confirmed decodes.

### Critical: Polyalphabetic treated as simple substitution
**Pitfall:** Applying a constant shift to polyalphabetic pages produces gibberish.
**Fix:** Always check `keys.txt` first. "Polyalphabetic" = per-position key.

### Transcription parsing
**Pitfall:** The master transcription uses `%` as page separator, not blank lines. The first chunk (before first `%`) is the delimiter definition header.
**Fix:** `pages_raw = content.split('%')[1:]` — skip the header.

### Image work environment
**Pillow not installable** in the hermes venv. Use pure-Python JPEG header parsing with `struct` module for image analysis.

### Working directory
Run from `/opt/data/Documents/Obsidian Vault/_agent/workings/liber-primus/` or use absolute paths.

## Reference: byte-strings

Four hex strings from hidden service pages (in `byte-strings` file):
- String 1: From `http://cu343l33nqa6rnw.onion/` — 512 hex chars
- String 2: From `http://fv7lyucmeozzd5j4.onion/` — 512 hex chars
- String 3: From `https://avowyfgl5lkzfj3n.onion/` — 512 hex chars
- String 4: Matrix from pages 49-51 — 320 hex chars

These may be cipher keys for unsolved pages. Try as Vigenère keys.

## Relationship to Other Cryptography Work

Liber Primus is the natural progression after Cryptopals Sets 1-7:
- **Cryptopals:** Modern crypto (AES, RSA, DH, SHA) — mathematical/algorithmic attacks
- **Liber Primus:** Historical ciphers (substitution, polyalphabetic, Gematria) + steganography — pattern recognition and constraint solving

## Session Progress Log

### June 2026 — Session 1
- Set up vault working directory with all reference files
- Identified 29-character Cicada rune alphabet
- Confirmed Key+Invert≡0 (mod 29) formula
- Created initial cipher solver framework

### June 2026 — Session 2
- **BREAKTHROUGH:** Discovered phonetic rune reading decodes 7 pages
- Decoded pages 3, 8, 9, 10, 11, 14, 72 with full text
- Identified philosophical themes: divinity, consumption, preservation, adherence
- Tried and failed: Caesar shifts, Vigenère with esoteric keys, hill climbing, frequency analysis
- Set up cron jobs for autonomous cracking
- **Key remaining question:** What cipher system do the other ~67 pages use?
