# LIBER PRIMUS - Page Tracker
## Solving from scratch. No reference solutions.

## Legend
- ⬜ = Not attempted
- 🔄 = In progress
- ✅ = Solved independently (verified against community)
- ❌ = Attempted, no solution yet
- 📝 = Has community solution but not yet solved by me

## Outguess File Summary
Pages with outguess data: 00, 01, 02, 03, 04, 06, 07, 08, 09, 10, 11, 12, 13, 17, 21, 43, 57-65, 68-71

Key outguess findings:
- **08.txt**: Contains pairs hint: `TL BE IE OV UT HT RE ID TS EO ST PO SO YR` / `SL BT II IY T4 DG UQ IM NU 44 2I 15 33 9M`
- **10-13.txt**: Magic squares embedded (Tor hidden service verification mechanism)
  - 10 & 13: Same square (border=3)
  - 11: Border=0
  - 12: Border=1
  - These are the "three magic squares" Cicada mentioned
- **00-03.txt**: PGP-signed hex hashes (SHA1 verification of solutions)
- **06, 07, 09, 17, 21, 43.txt**: 58KB binary files (outguess steganography output)
- **57-65, 68-71.txt**: 58KB binary files (outguess steganography output for later pages)

## My Alphabet Discovery (from plaintext sections)
29-rune Cicada alphabet: ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ

### Confirmed mappings from plaintext:
| Rune | Sound | Source word |
|------|-------|-------------|
| ᚠ | f | wisdom, function |
| ᚢ | u | totient, function |
| ᚣ | y | encrypted |
| ᚦ | th | the, this, things |
| ᚩ | o | some, totient |
| ᚪ | a | primes, are, sacred |
| ᚫ | ae/e | ethereal |
| ᚱ | r | primes, sacred |
| ᚳ | c/k | sacred(c), know(k) |
| ᚷ | g | analog |
| ᚹ | w | wisdom, know |
| ᚻ | h | should |
| ᚾ | n | function, totient |
| ᛁ | i | wisdom, is |
| ᛄ | j | (unconfirmed) |
| ᛇ | ? | unknown |
| ᛈ | p | primes, encrypted |
| ᛉ | ? | unknown |
| ᛋ | s | some, sacred, is |
| ᛏ | t | totient, the |
| ᛒ | b | be, buffers |
| ᛖ | e | encrypted, some |
| ᛗ | m | wisdom, some |
| ᛚ | l | all, carnal |
| ᛝ | ng | things |
| ᛞ | d | wisdom, void |
| ᛟ | ? | unknown |
| ᛠ | ea | ethereal |
| ᛡ | io | function |

### Known digraphs:
- ᚦ = th
- ᛝ = ing (in "things" = ᚦᛝᛋ = th-ing-s)
- ᛡ = io (in "function")
- ᛠ = ea (in "ethereal")
- ᚫ = ae (ash, in "ethereal")
- ᛋᚻ = sh (in "should")

### Conflicts to resolve:
- ᚳ = c or k? (sacred vs know)
- ᚢ = u or v? (totient vs void)

## Page-by-Page Status

### Section 0.x (Pages 00-74)

| Page | Cipher Type | Status | My Decode | Notes |
|------|------------|--------|-----------|-------|
| 00 | substitution | ⬜ | - | Outguess: PGP hex hashes |
| 01 | poly+divinity? | ⬜ | - | Outguess: PGP hex hashes |
| 02 | ? | ⬜ | - | Outguess: PGP hex hashes |
| 03 | sub+invert_gematria? | ✅ | "some wisdom the primes are sacred..." | PHONETIC READING. Anglo-Saxon rune names |
| 04 | ? | ⬜ | - | Outguess: 7KB data |
| 05 | poly+firfumferenfe? | ⬜ | - | No outguess |
| 06 | ? | ⬜ | - | Outguess: 58KB binary |
| 07 | ? | ⬜ | - | Outguess: 58KB binary |
| 08 | ? | ✅ | "the loss of divinity we consume too much because we believe two errors within the deception" | Phonetic reading. Outguess has pair hints |
| 09 | ? | ✅ | "we preserve things because we believe we are weak if we lose them this is the deception" | Phonetic reading |
| 10 | ? | ✅ | "divinity some wisdom amass great wealth never become attached program your mind program reality" | Phonetic reading. Outguess: magic square |
| 11 | ? | ✅ | Phonetic re | ading confirmed. Outguess: magic square |
| 12 | ? | ⬜ | - | Outguess: magic square |
| 13 | ? | ⬜ | - | Outguess: magic square |
| 14 | ? | ✅ | "an instruction question all things discover truth inside yourself follow your truth impose nothing on others know this" | Phonetic reading |
| 15-16 | ? | ⬜ | - | No outguess |
| 17 | ? | ⬜ | - | Outguess: 58KB binary |
| 18-20 | ? | ⬜ | - | No outguess |
| 21 | ? | ⬜ | - | Outguess: 58KB binary |
| 22-42 | ? | ⬜ | - | No outguess |
| 43 | ? | ⬜ | - | Outguess: 58KB binary |
| 44-56 | ? | ⬜ | - | No outguess |
| 57-65 | ? | ⬜ | - | Outguess: 58KB binary each |
| 66-67 | ? | ⬜ | - | No outguess |
| 68-71 | ? | ⬜ | - | Outguess: 58KB binary each |
| 72 | ? | ✅ | "the instar tunnel to the surface we must shed our own circumferences find the divinity within and emerge" | Phonetic reading |
| 73-74 | ? | ⬜ | - | No outguess |

### My Phonetically Solved Pages: 3, 8, 9, 10, 11, 14, 72 (7 pages)

## Solving Approach

### Phase 1: Read every page image, transcribe runes, attempt phonetic decode
- Use Elder Futhark phonetic values
- Each rune → its Anglo-Saxon name initial sound
- Read words directly where possible
- Pages with readable English are "plaintext" sections where cipher is minimal

### Phase 2: Identify cipher patterns from plaintext/ciphertext pairs
- Where phonetic works → that section's cipher IS phonetic rune substitution
- Where phonetic fails → additional cipher layer applied
- Build mapping from working pages to understand non-working ones

### Phase 3: Decode additional pages using discovered patterns
- Apply cipher transformations systematically
- Document every attempt

### Phase 4: Mark as solved only when decoded independently
- After independent decode, can verify against community solutions

---
*Last updated: Working session restart - committing to fresh approach*
