# Liber Primus — Cipher System Deep Reference
## Dyrne, June 2026

---

## Rune Inventory

### 29 Alphabet Characters (confirmed from corpus analysis)
Frequency-ordered from the full transcription corpus (45,179 total runes):

| Rune | Count | Frequency | Notes |
|------|-------|-----------|-------|
| ᚪ | 1732 | 3.83% | Most frequent |
| ᛈ | 1703 | 3.77% | |
| ᛖ | 1696 | 3.75% | |
| ᛁ | 1683 | 3.73% | |
| ᛠ | 1650 | 3.65% | Extra rune (not in Elder Futhark) |
| ᛡ | 1639 | 3.63% | Extra rune |
| ᛋ | 1627 | 3.60% | |
| ᛏ | 1625 | 3.60% | |
| ᚢ | 1622 | 3.59% | |
| ᚩ | 1609 | 3.56% | Variant of ᚨ (ansuz) with vertical stem |
| ᚳ | 1604 | 3.55% | Variant of ᚲ (kenaz) |
| ᛟ | 1591 | 3.52% | |
| ᛞ | 1554 | 3.44% | |
| ᛚ | 1546 | 3.42% | |
| ᚹ | 1544 | 3.42% | |
| ᚠ | 1543 | 3.42% | |
| ᚾ | 1543 | 3.42% | |
| ᚦ | 1540 | 3.41% | |
| ᛝ | 1533 | 3.39% | Ingwaz — in Elder Futhark |
| ᚱ | 1530 | 3.39% | |
| ᛗ | 1524 | 3.37% | |
| ᚣ | 1505 | 3.33% | Extra rune |
| ᚫ | 1482 | 3.28% | Variant of ᚩ with crossbar |
| ᛄ | 1475 | 3.26% | **SEPARATOR** (word boundary marker) |
| ᛉ | 1475 | 3.26% | |
| ᛒ | 1451 | 3.21% | |
| ᚻ | 1407 | 3.11% | Variant of ᚺ (hagalaz) |
| ᚷ | 1400 | 3.10% | |
| ᛇ | 1346 | 2.98% | |

**Expected frequency for 29-char uniform distribution:** 3.45%
**Observation:** All runes within ±0.5% of uniform — confirms cipher is well-balanced.

### Separator Characters
- **ᛄ** (U+16C4) — word/phrase boundary in transcription format
- **ᛌ** (U+16CC) — clause marker in transcription
- **ᛮ** (U+16EE) — rare special character (possibly ᛝ variant)

### Variant Glyphs
Liber Primus uses several rune variants not in standard Elder Futhark:
- ᚩ (vs ᚨ/ansuz) — Othala-like with extended baseline
- ᚳ (vs ᚲ/kenaz) — C-form variant  
- ᚻ (vs ᚺ/hagalaz) — H-variant with crossbar
- ᚫ vs ᚩ — crossbar-asuz variants

These are DISTINCT characters in the Cicada system, not transcription errors.

---

## Page Index and Cipher Types

From `liber-primus__index.txt` and `liber-primus__keys.txt`:

| Section | Page | Content | Cipher Type |
|---------|------|---------|-------------|
| 0.0 | 1/-16 | A WARNING | Substitution. Invert Gematria. |
| 0.1 | 3/-14 | WELCOME + WISDOM | Polyalphabetic. Key: "divinity" |
| 0.2 | 6/-11 | A KOAN + INSTRUCTION | Substitution. |
| 0.3 | 10/-7 | THE LOSS OF DIVINITY | Substitution. Invert Gematria. Key: 3 |
| 0.4 | 14/-3 | A KOAN + INSTRUCTION | Substitution. |
| 0.5 | 17/0 | First runic page (ᛋᚻᛖᚩᚷᛗᛡᚠ ᛋᚣᛖᛝᚳ) | Polyalphabetic. Key: "firfumferenfe" |
| 0.6 | 20/3 | THE ENLIGHTENED MAN | Substitution. (has Key/Invert in headlines = poly) |
| 0.7 | 25/8 | ROOTS | — (no annotation) |
| 0.8 | 32/15 | MOEBIUS | — (no annotation) |
| 0.9 | 40/23 | DOTS/MAYFLY | — (no annotation, but poly from headlines) |
| 0.10 | 44/27 | WING | — (no annotation) |
| 0.11 | 50/33 | CUINFORM | — (no annotation) |
| 0.12 | 57/40 | PLANTS | — (no annotation) |
| 0.13 | 73/56 | AN END | — (no annotation) |
| 0.14 | 74/57 | A PARABLE | — (no annotation) |

Note: Deeper sections (0.15+) not in keys.txt. Additional ~60 image pages exist beyond indexed sections.

---

## Constraint Equations from Confirmed Decodes

Each confirmed (cipher_rune, plain_letter) gives us an equation:
`num(cipher_rune) = (num(plain_letter_in_cicada_alphabet) + shift) mod 29`

For **simple substitution** (constant shift):
`num(cipher_rune1) - num(cipher_rune2) ≡ num(letter1) - num(letter2) (mod 29)`

For **polyalphabetic** (per-position):
`num(cipher_rune_i) = (key_value_i) ` ... where key_i = plain rune number

### Confirmed Pair Inventory (from headlines)

Source: `liber-primus__known-plain-text--headlines.txt`

```
Page      Cipher Rune    Plain    Key    Invert
0.6.2.5   ᛞ              A        1      28
0.6.2.5   ᚩ              N        6      23
0.6.2.5   ᛟ              K        12     17
0.6.2.5   ᛏ              N        22     7
0.6.2.5   ᚦ              O        1      28    ← Same Key/Invert as A above
0.6.2.5   ᚫ              W        11     18

0.6.2.6   ᚳ              T        26     3
0.6.2.6   ᚹ              H        4      25
0.6.2.6   ᛄ              I        9      20    ← Separator? Or part of word?
0.6.2.6   ᛉ              S        21     8
0.6.2.6   ᛠ              I        24     5
0.6.2.6   ᚷ              S        15     14

0.9.0.0   ᚢ              O        2      27
0.9.0.0   ᚪ              F        5      24
0.9.0.0   ᚹ              F        15     14    ← Same cipher rune, different plain!
0.9.0.0   ᛝ              O        20     9
0.9.0.0   ᚷ              R        25     4
0.9.0.0   ᛁ              A        23     6
0.9.0.0   ᛇ              N        6      23    ← Same as ᚩ→N above
0.9.0.0   ᛏ              D        10     19

0.10.1.0  ᛞ              A        1      28    ← Same as 0.6.2.5 ᛞ→A ✓
0.10.1.0  ᛇ              N        3      26    ← Different from ᛏ→N above
0.10.1.0  ᛉ              E        8      21    ← Same cipher rune as 0.6.2.6 ᛉ→S
0.10.1.0  ᚳ              P        21     8
0.10.1.0  ᚠ              I        19     10
0.10.1.0  ᛁ              P        13     16
0.10.1.0  ᚪ              H        17     12    ← Different from ᚪ→F above
0.10.1.0  ᚹ              A        20     9     ← Different from ᚹ→F and ᚹ→H above
0.10.1.0  ᚻ              N        9      20
0.10.1.0  ᚷ              Y        25     4     ← Same Key as ᚷ→R above
```

### Polyalphabetic Confirmation Table

Cipher runes that map to MULTIPLE different letters (proving polyalphabetic cipher):

| Cipher Rune | Letter 1 | Letter 2 | Letter 3 |
|-------------|----------|----------|----------|
| ᛞ | A (0.6.2.5) | A (0.10.1.0) | — |
| ᛏ | N (0.6.2.5) | D (0.9.0.0) | — |
| ᛇ | I (0.6.2.6) | N (0.10.1.0) | N (0.9.0.0) |
| ᛉ | S (0.6.2.6) | E (0.10.1.0) | — |
| ᚳ | T (0.6.2.6) | P (0.10.1.0) | — |
| ᚠ | I (0.10.1.0) | (from divinity page) | — |
| ᛁ | S' (0.6.2.6) | A (0.9.0.0) | P (0.10.1.0) |
| ᚪ | F (0.9.0.0) | H (0.10.1.0) | — |
| ᚹ | H (0.6.2.6) | F (0.9.0.0) | A (0.10.1.0) |
| ᚷ | S (0.6.2.6) | R (0.9.0.0) | Y (0.10.1.0) |

ᚹ maps to THREE different letters! This is the smoking gun: the cipher is polyalphabetic across these pages. The Key/Invert values shift per position.

### Consistent Pairs (same cipher rune → same letter across pages)
- ᛞ → A (appears consistently in 0.6.2.5 and 0.10.1.0) with Key 1, Invert 28
- ᚩ→N and ᛇ→N same Invert 23, Key 6 → These are the SAME position type in the key stream

This means: positions in the key stream with Key=6, Invert=23 always produce N, regardless of which cipher rune is there.

Wait — that contradicts. If Key=6 always means the PLAINTEXT rune is at position 6 (= N), then the cipher rune at that position = Cicada_alphabet[Invert=23]. But different cipher runes can't both be at Cicada position 23.

Unless the "Invert" column means something different for different character types...
OR the headlines parsing is incorrect and I'm misreading the format.

---

## Image File Sizes (Steganographic Indicator)

Unusually large pages that may contain hidden data:

| Page | Full Size | Unsolved Size | Notes |
|------|-----------|---------------|-------|
| 00 | 169KB | 696KB | Warning page (English text) |
| 01 | 1.5MB | — | Welcome page |
| 03 | 893KB | 600KB | Divinity |
| 04 | 1.2MB | 677KB | Koan |
| 10 | **4.2MB** | 618KB | Wing — largest, complex imagery |
| 11 | 713KB | 609KB | Cuinform |
| 12 | 703KB | 609KB | — |
| 13 | **2.1MB** | 619KB | — |
| 58-74 | 750-803KB each | 318-662KB | Later pages |
| **Unsolved average** | — | **~560KB** | Significantly smaller |

Page 10 at 4.2MB is a strong steganographic candidate — nearly 7× larger than unsolved pages. The extra data density suggests embedded information.

---

## Byte Strings from Hidden Services

Four hex strings from Tor hidden services (in `byte-strings/byte-strings`):
1. 1024 hex chars (512 bytes) — from cu343l33nqaekrnw.onion
2. 1024 hex chars (512 bytes) — from fv7lyucmeozzd5j4.onion  
3. 1024 hex chars (512 bytes) — from avowyfgl5lkzfj3n.onion
4. 640 hex chars (320 bytes) — matrix from pages 49-51

These are potential keys or additional cipher material. The first three are 512 bytes each, XOR-able with page text of similar length.
