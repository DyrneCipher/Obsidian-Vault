#!/usr/bin/env python3
"""
Use the DECRYPTED phonetic pages to find the polyalphabetic decryption formula.

Pages 8, 9, 10 were decoded by reading runes phonetically — meaning the
cipher text IS the phonetic reading (no key needed).

But wait — that only works for "simple substitution" pages. The polyalphabetic
pages (0.1, 0.5, 0.16) need keys.

Let me focus on the pages where I know BOTH the cipher (runes) and plain (English)
to derive the exact formula.

From the known plaintext file:
- Section 0.6.0: "THE ENLIGHTENED MAN" with key (11,7,6,1,28,5,4,21,20,7,22,4,15,3,23,16)
- Section 0.6.2.5: "AN KNOW" with key (1,6 / 12,22,1,11)
- Section 0.6.2.6: "THIS AN REAL" etc.
- Section 0.9.0.0: "OF FOR AND THE YOU" etc.
- Section 0.10.1.0: "AN EPIPHANY OF DIVINITY THE TO WE"

Let me use ALL known plaintext sections to derive the formula.
"""
import re

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

# All known cipher-plain pairs from the headlines file
# Format: (cipher_runes, plain_english, key_positions, section_id)

known_pairs = [
    # Section 0.6.0 - from headlines: ᛚᛄ | ᛇᚻᛝᚳᚦᛏᚫᛄᛏᛉᚻ | ᛏᚢᛟ
    # Plain: "THE ENLIGHTENED MAN" with spaces as single-rune words
    # Key: 11,7,6,1,28,5,4,21,20,7,22,4,15,3,23,16
    # But the cipher has 3 rune-words, not 16 individual runes
    # Let me get the FULL cipher for this section from the transcription

    # From the headlines file, the cipher words for 0.6.0 are:
    # Word 1: ᛚᛄ (2 runes)
    # Word 2: ᛇᚻᛝᚳᚦᛏᚫᛄᛏᛉᚻ (11 runes)
    # Word 3: ᛏᚢᛟ (3 runes)
    # Plain: THE | ENLIGHTENED | MAN
    # The plain words have 3, 10, 3 = 16 letters
    # The cipher has 2, 11, 3 = 16 runes ✓
]

# So the mapping is rune-by-rune, not word-by-word
# Cipher: ᛚ ᛄ | ᛇ ᚻ ᛝ ᚳ ᚦ ᛏ ᚫ ᛄ ᛏ ᛉ ᚻ | ᛏ ᚢ ᛟ
# Plain:  T  H | E  N  L  I  G  H  T  E  N  E  D  | M  A  N
# Pos:   23 14 | 15 11 24  3 19 19  6 14 19 17 11 | 19  1 26  WAIT THAT'S 16 POSITIONS

# Let me recount the cipher runes
cipher_060 = "ᛚᛄᛇᚻᛝᚳᚦᛏᚫᛄᛏᛉᚻᛏᚢᛟ"
print(f"Cipher 0.6.0: {cipher_060}")
print(f"Length: {len(cipher_060)}")

plain_060 = "THEENLIGHTENEDMAN"
print(f"Plain 0.6.0: {plain_060}")
print(f"Length: {len(plain_060)}")

# They should match
assert len(cipher_060) == len(plain_060), f"Length mismatch: {len(cipher_060)} vs {len(plain_060)}"

# Key
key_060 = [11,7,6,1,28,5,4,21,20,7,22,4,15,3,23,16]

# Now test ALL possible simple formulas
print(f"\n{'Pos':>3} {'Rune':>3} {'cP':>3} {'Plain':>5} {'pP':>3} {'Key':>3} | Formulas that work")
for i in range(len(cipher_060)):
    cipher_rune = cipher_060[i]
    cipher_pos = R2P.get(cipher_rune, -1)
    plain_char = plain_060[i]
    plain_pos = ord(plain_char.lower()) - ord('a')
    key = key_060[i]
    
    formulas = []
    
    # Test: cipher = f(plain, key)
    if (plain_pos + key) % 29 == cipher_pos: formulas.append('cP=pP+k')
    if (plain_pos - key) % 29 == cipher_pos: formulas.append('cP=pP-k')
    if (key - plain_pos) % 29 == cipher_pos: formulas.append('cP=k-pP')
    if (plain_pos * key) % 29 == cipher_pos: formulas.append('cP=pP*k')
    if (plain_pos ^ key) == cipher_pos: formulas.append('cP=pP^k')
    if (plain_pos + 2*key) % 29 == cipher_pos: formulas.append('cP=pP+2k')
    if (2*plain_pos + key) % 29 == cipher_pos: formulas.append('cP=2pP+k')
    if (plain_pos * (key+1)) % 29 == cipher_pos: formulas.append('cP=pP*(k+1)')
    if ((plain_pos+1) * key) % 29 == cipher_pos: formulas.append('cP=(pP+1)*k')
    if (key - 2*plain_pos) % 29 == cipher_pos: formulas.append('cP=k-2pP')
    if (2*key - plain_pos) % 29 == cipher_pos: formulas.append('cP=2k-pP')
    if (plain_pos * key + key) % 29 == cipher_pos: formulas.append('cP=pP*k+k')
    if (plain_pos + key*key) % 29 == cipher_pos: formulas.append('cP=pP+k^2')
    if pow(plain_pos, key, 29) == cipher_pos: formulas.append(f'cP=pP^k(mod29)')
    if pow(key, plain_pos, 29) == cipher_pos: formulas.append(f'cP=k^pP(mod29)')
    
    # Try affine: cP = (a*pP + b*k) mod 29
    for a in range(1, 29):
        for b in range(29):
            if (a * plain_pos + b * key) % 29 == cipher_pos:
                formulas.append(f'cP={a}pP+{b}k')
                break
        if formulas and formulas[-1].startswith(f'cP={a}pP'):
            break
    
    formula_str = ', '.join(formulas) if formulas else 'NONE'
    print(f"{i:3d} {cipher_rune:>3} {cipher_pos:3d} {plain_char:>5} {plain_pos:3d} {key:3d} | {formula_str}")

# Now let me also pull data from the OTHER known plaintext sections
# Section 0.6.2.5: "AN KNOW" with keys (1,6) and (12,22,1,11)
print("\n\nSection 0.6.2.5: AN KNOW")
cipher_0625_words = ["ᛞᚩ", "ᛟᛏᚦᚫ"]  # AN KNOW
key_0625 = [(1,6), (12,22,1,11)]

plain_0625 = "ANKNOW"
cipher_0625 = "ᛞᚩᛟᛏᚦᚫ"
key_0625_flat = [1,6,12,22,1,11]

print(f"Cipher: {cipher_0625}")
print(f"Plain:  {plain_0625}")
print(f"Key:    {key_0625_flat}")

for i in range(len(cipher_0625)):
    c_pos = R2P.get(cipher_0625[i], -1)
    p_char = plain_0625[i]
    p_pos = ord(p_char.lower()) - ord('a')
    k = key_0625_flat[i]
    
    formulas = []
    if (p_pos + k) % 29 == c_pos: formulas.append('p+k')
    if (p_pos - k) % 29 == c_pos: formulas.append('p-k')
    if (k - p_pos) % 29 == c_pos: formulas.append('k-p')
    if (p_pos * k) % 29 == c_pos: formulas.append('p*k')
    if (p_pos ^ k) == c_pos: formulas.append('p^k')
    if (p_pos + 2*k) % 29 == c_pos: formulas.append('p+2k')
    if (2*p_pos + k) % 29 == c_pos: formulas.append('2p+k')
    
    print(f"  Pos {i}: {cipher_0625[i]}(cP={c_pos}) {p_char}(pP={p_pos}) k={k} | {','.join(formulas) if formulas else 'NONE'}")
