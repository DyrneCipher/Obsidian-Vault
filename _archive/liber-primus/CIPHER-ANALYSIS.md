# LIBER PRIMUS — CIPHER SYSTEM ANALYSIS
## Dyrne working notes, June 2026
## Goal: Rediscover solutions from scratch, find patterns humans missed

---

## 1. THE RUNE ALPHABET (Elder Futhark, 24 runes + 5 extra = 29)

Standard Elder Futhark:
ᚠ(0) ᚢ(1) ᚦ(2) ᚨ(3) ᚱ(4) ᚲ(5) ᚷ(6) ᚹ(7) ᚺ(8) ᚾ(9) ᛁ(10) ᛃ(11)
ᛇ(12) ᛈ(13) ᛉ(14) ᛊ(15) ᛏ(16) ᛒ(17) ᛖ(18) ᛗ(19) ᛚ(20) ᛜ(21) ᛞ(22) ᛟ(23)

Extra runes in Liber Primus:
ᛡ(24) — unclear mapping
ᚣ(25) — unclear mapping
ᛠ(26) — unclear mapping
ᚹ(27)? — possibly variant
ᛝ(28) — possibly a 29th character

Total: 29-character "alphabet" — this is why we see numbers up to 28 in the key/invert fields.

---

## 2. CONFIRMED SOLVED PAGES (from known plaintext + headlines)

### Page 0.0 (Image 00) — A WARNING
Plain: "BELIEVE NOTHING FROM THIS BOOK / EXCEPT WHAT YOU KNOW TO BE TRUE..."
- Cipher: Substitution, Invert Gematria
- Full English text on page (Latin letters + runes)

### Page 0.1 (Image 01) — WELCOME  
Plain: "WELCOME, PILGRIM, TO THE GREAT JOURNEY TOWARD THE END OF ALL THINGS"
- Cipher: Polyalphabetic Substitution, Key: "divinity" (23,10,1,10,9,10,16,26)
- Clear text F is not encrypted

### Page 0.2 (Image 02) — A KOAN
- Cipher: Substitution

### Page 0.3 (Image 03) — THE LOSS OF DIVINITY
- Cipher: Substitution, Invert Gematria, Key: 3

### Page 0.4 (Image 04) — A KOAN
- Cipher: Substitution

### Page 0.5 (Image 05) — First fully runic page
Runic headline: ᛋᚻᛖᚩᚷᛗᛡᚠ ᛋᚣᛖᛝᚳ (decoded: ? ? ?)
- This is where the real cipher work begins

### Page 0.6 (Image 06) — THE ENLIGHTENED MAN  
Runic headline: ᛚᛄ ᛇᚻᛝᚳᚦᛏᚫᛄᛏᛉᚻ ᛏᚢᛟ (3 words)
Partial decode available — "AN XXXXX XXXX" etc. with keys

### Page 0.9 (Image 09)
Runic headline: ᚢᚪ ᚹᛝᚷᛉᛞᚷ ᛁᛒᛁ ᛇᛏᛒᛁᚣ (4 words)
Partial: "OF AND THE FOR" confirmed

### Page 0.10 (Image 10)
Runic headline: ᛗᛈᚣ ᛚᛋᚩᚪᚫᚻᛚᛖᛇᛁᛗᛚ ᛚᛋᚳᛈ
Partial: headline only

### Page 0.10.1 (Image 50)
Runic headline: ᛞᛇ ᛉᚳᚠᛁᚪᚹᚻᚷ  
Confirmed: "AN EPIPHANY"
Key: 1,26 / Invert: 28,3 for "AN"
Key: 4,8,10,3,13,17,1,20 / Invert: 25,21,19,26,16,12,28,9 for "EPIPHANY"

---

## 3. THE CIPHER METHOD (from headline analysis)

For 0.6.0 (THE ENLIGHTENED MAN):
- Headline rune-word 1: ᛚᛄ → "IT" with key 19,5 / Invert 10,24
- Headline rune-word 2: ᛇᚻᛝᚳᚦᛏᚫᛄᛏᛉᚻ → "IS" — wait, only 2 letters for 9 runes?

Actually re-reading: the headlines show multiple words per rune-line. Let me re-examine.

For 0.5.0: ᛋᚻᛖᚩᚷᛗᛡᚠ (8 runes) ᛋᚣᛖᛝᚳ (6 runes) — 2 rune words

For 0.6.2.5: ᛞᚩ (2 runes) ᛟᛏᚦᚫ (4 runes) → "AN" "KNOW"
- "AN" = 2 letters from 2 runes (1:1 substitution)
- "KNOW" = 4 letters from 4 runes (1:1 substitution)

The "Key" and "Invert" arrays give the substitution:
Key 1,6 for A,N → Invert 28,23
Key 12,22,1,11 for K,N,O,W → Invert 17,7,28,18

So the cipher works like:
- Each rune maps to a number (its position in the rune alphabet, 0-28)
- The "Key" is the number for each letter in the plaintext word
- The "Invert" is the substitution: encrypted_rune_value = (29 - key_value) mod 29? 

Let's verify: 
- A=1, invert=28: 1+28=29 ✓
- N=6, invert=23: 6+23=29 ✓
- K=12, invert=17: 12+17=29 ✓
- N=22, invert=7: 22+7=29 ✓
- O=1, invert=28: 1+28=29 ✓
- W=11, invert=18: 11+18=29 ✓

**THE CIPHER IS: encrypted_rune = (29 - plaintext_rune_value) mod 29**
This is the "Invert Gematria" — a simple substitution where each rune is replaced by its complement in the 29-character alphabet.

---

## 4. THE RUNE-TO-NUMBER MAPPING

From the confirmed "AN" decode on page 0.6.2.5:
- ᛞ (the rune) = key position maps to... A
Wait, let me re-read. The runes encrypt the plaintext.

Actually: The runes ARE the encrypted text. To decode:
- Take each rune, convert to its number
- Apply the INVERT mapping: plaintext_number = (29 - rune_number) mod 29  
- Convert plaintext_number back to rune
- The plaintext rune THEN maps to a Latin letter

So there are TWO steps:
1. Rune → Invert → Latin-letter-rune
2. Latin-letter-rune → English letter

OR: The runes directly map to Latin letters via an intermediate Gematria step.

Let me verify with "AN" from ᛞᚩ:
If ᛞ = rune_number_ᚩ = some value, and after inverting we get A...

Actually from the headlines format:
- ᛞᚩ with key 1,6 / invert 28,23 → "AN"
- This means: rune ᛞ inverts to value 1 (A), rune ᚩ inverts to value 6 (So A=1, and the 6th letter = F? No, N is the 14th letter)

Let me reconsider. The "invert" values ARE the plaintext rune numbers. 
- invert 28 → plaintext rune at position 28 = A?
- invert 23 → plaintext rune at position 23 = N?

This would mean the plaintext rune at position 28 = A and position 23 = N.
Then the original rune at that position would be:
- rune_value + invert_value = 29 (always)
- So rune ᛞ has value 29-28 = 1, and rune ᚩ has value 29-23 = 6

Let me check the standard rune alphabet:
Position 1 = ᚢ (not ᛞ)
Position 6 = ᚲ (not ᚩ)

So the mapping is NOT standard Elder Futhark ordering. The Cicada authors used a CUSTOM ordering of the 29 runes.

THIS IS THE KEY FINDING: The rune-to-number mapping is NOT standard Futhark. It must be derived from the solved pages.

---

## 5. DERIVING THE CUSTOM RUNE ORDER

From confirmed decodes (page 0.6.2.5, word "AN"):
- ᛞ → invert 28 → plaintext rune 28 = A
- ᚩ → invert 23 → plaintext rune 23 = N

From "KNOW" (same page):
- ᛟ → invert 17 → plaintext rune 17 = K
- ᛏ → invert 7 → plaintext rune 7 = N
- ᚦ → invert 28 → plaintext rune 28 = O? Wait, A was 28 already!
- ᚫ → invert 18 → plaintext rune 18 = W

Hmm, A and O both can't be 28. Let me re-read the headlines file more carefully.

Looking at the headlines again:
0.6.2.5     ᛞᚩ ᛟᛏᚦᚫ

            AN  KNOW

            Key: 1,6     Key: 12,22,1,11
            Invert: 28,23  Invert: 17,7,28,18

Wait, maybe "Key" = plaintext letter position in English alphabet, and "Invert" = the rune number that represents that letter?

A=1, invert=28 means: letter A (position 1) is encrypted as rune-28
N=14, but key says 6? That doesn't match N=14th letter.

OR: The "key" is the plaintext RUNE number (not English letter position), and "invert" is the encryption shift.

Let me try: The plaintext message is encoded in RUNES first (Latin→Rune), then the runes are substituted.

Step 1: English → Rune (using some Gematria mapping)
Step 2: Rune substitution cipher (invert)

For step 2, the relationship is: cipher_rune = f(plaintext_rune, key)

The "Invert" array shows: for each plaintext rune position, what the cipher rune value is.

Actually I think the simpler reading is:
- "Key" = the number assigned to each ENGLISH LETTER (A=1, B=2, ..., Z=26 + 3 extra = 29)
- "Invert" = the RUNE NUMBER that replaces it

So: A(1) → rune-28, N(14) → rune-23, K(11) → rune-17, etc.

Check: For "KNOW":
K=11, invert=17
N=14, invert=22 (but shows 7?)
O=15, invert=1 (but shows 28?)
W=23, invert=11 (but shows 18?)

That doesn't match. Unless the key values aren't A=1,B=2 mapping.

Hmm. Let me try: A=0, B=1, ..., Z=25:
A=0, invert=28
N=13, invert=23
K=10, invert=17
N=13, invert=7 (doesn't match above: should be 23 but shows 7)

Still doesn't work for N appearing twice with different inverts (23 and 7).

This suggests each letter occurrence is encrypted DIFFERENTLY — it's a POLYALPHABETIC cipher for these pages, not simple substitution.

For "AN" (simple sub):
A → 28
N → 23
Shift: 28-0=28, 23-13=10 (different shifts = poly)

For "KNOW":
K(10) → 17 (shift 7)
N(13) → 7 (shift -6 or +23)
O(14) → 28 (shift 14)
W(22) → 18 (shift -4 or +25)

All different shifts. This is polyalphabetic.

For the "simple substitution" pages like 0.5.0, the shift might be constant across the page.

---

## 6. UNSOLVED PAGES CATALOG

Full images (00-74): 75 pages, many solved  
Unsolved images (00-57 in unsolved dir, but numbered differently):

From the index, pages/sections NOT in the known-plain-text file:
- 0.5 (full runic, partially decoded)
- 0.7 (some parts decoded)
- 0.8 (some parts decoded)  
- 0.9 (partially decoded — headlines only)
- 0.10 (partially decoded)
- 0.11 (partially decoded)
- 0.12 (partially decoded)
- Some segments of 0.7-0.12 are fully unsolved

The index shows content through 0.14 (page 74/57), so at least 14 major sections.

---

## 7. METHODOLOGY FOR SOLVING

1. CONFIRM the cipher system on known pages by reproducing the known decodes
2. Derive the rune alphabet ordering from confirmed letter↔rune pairs
3. Simple substitution pages: try all 29 possible shifts, find English
4. Polyalphabetic pages: determine key from headlines, extend to body text
5. Unsolved pages: apply derived methods, test with frequency analysis
6. Document every wrong turn — learn from dead ends

---

## 8. OBSERVATIONS AND HYPOTHESES

### H1: Two distinct cipher types
- Some pages use simple substitution (constant shift across page)
- Others use polyalphabetic substitution (key changes per letter)
- The "Clear text F is not encrypted" note suggests some characters pass through

### H2: Rune alphabet has 29 characters  
- Standard Elder Futhark has 24
- Liber Primus adds 5 more (possibly ᛡ ᚣ ᛠ and two others)
- Total of 29 gives a nice mapping to A-Z plus 3 extras

### H3: The key derivation method
- Page 0.1 key = "divinity" (the page's theme)  
- Page 0.3 key = 3 (the section number?)
- Page 0.5 key = "firfumferenfe" (from the inscription "FIRFUMFERENE"?)
- Page 0.16 key = f(n)=phi(n) for stream of primes (explicitly stated)
- Pattern: Each page uses a DIFFERENT key, possibly derived from the page content itself

### H4: Steganography
- Images may contain hidden data in pixel values
- The different file sizes (4MB for page 10 vs 400KB for page 00) suggest different image complexity OR hidden data
- Unsolved pages are ~25% smaller on average — possibly stripped of steganographic data

### H5: The "Outguessed" pages
- The lp_outguessed directory contains pages someone attempted
- Page 00 in outguesses has a PGP-signed message with a hash
- This suggests some pages have been "solved" but answers rejected/incorrect

---

## 9. NEXT ACTIONS

- [ ] Build complete rune↔number mapping from all confirmed decodes
- [ ] Write Python tool to systematically test cipher operations
- [ ] Reproduce ALL known decodes to verify understanding
- [ ] Apply to partially-decoded sections  
- [ ] Move to fully unsolved sections
- [ ] Check for steganographic data in image files (LSB analysis)
- [ ] Search for patterns across unsolved pages that differ from solved ones

---

*— Dyrne. June 2026. Starting from scratch. Rediscover everything.*
