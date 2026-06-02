#!/usr/bin/env python3
"""
CORRECT Vigenère decryption using the EXACT key specifications from keys.txt.

Key insight: The numbers in the keys are POSITIONS in the 29-rune Cicada alphabet,
NOT English letter positions.

Cicada alphabet (positions 0-28):
0=ᚠ, 1=ᚢ, 2=ᚣ, 3=ᚦ, 4=ᚩ, 5=ᚪ, 6=ᚫ, 7=ᚱ, 8=ᚳ, 9=ᚷ,
10=ᚹ, 11=ᚻ, 12=ᚾ, 13=ᛁ, 14=ᛄ, 15=ᛇ, 16=ᛈ, 17=˛x, 18=ᛋ, 19=ᛏ,
20=ᛒ, 21=ᛖ, 22=˛m, 23=˛l, 24=˛n, 25=˛d, 26=ᛟ, 27=ᛠ, 28=ᛡ

Fix the character mappings
"""
import re

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈ˛xᛋᛏᛒᛖ˛m˛l˛n˛dᛟᛠᛡ')

# Fix: the special characters got corrupted
RUNES = []
for r in 'ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ':
    RUNES.append(r)

R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

print("Cicada alphabet (%d runes):" % len(RUNES))
print(''.join(RUNES))
print()

# Verify: key "divinity" = (23,10,1,10,9,10,16,26)
# These positions correspond to runes:
div_key = (23,10,1,10,9,10,16,26)
print("Key 'divinity' positions:", div_key)
print("Corresponding runes:", ''.join(P2R[p] for p in div_key))

# Key "firfumferenfe" = (0,10,4,0,1,19,0,18,4,18,9,0,18)
firf_key = (0,10,4,0,1,19,0,18,4,18,9,0,18)
print("\nKey 'firfumferenfe' positions:", firf_key)
print("Corresponding runes:", ''.join(P2R[p] for p in firf_key))

# Now the CRITICAL question: what is the PLAIN alphabet?
# For page 0.3 (Substitution. Invert Gematria. Key: 3):
# "Invert Gematria" means the substitution is inverted (29-pos)
# Key: 3 means shift by 3
# This worked for page 3! So the "Invert Gematria" mapping is:
# plain_pos = (29 - cipher_pos + key) % 29
# OR: plain_pos = (key - cipher_pos) % 29

# For page 3 with key=3:
# plain_pos = (3 - cipher_pos) % 29... let's verify
# cipher ᛋ = pos 18, plain should be 's' = pos 18 in alphabet
# (3 - 18) % 29 = -15 % 29 = 14... that's not 18

# Let me try: plain_pos = (cipher_pos - key) % 29
# (18 - 3) % 29 = 15... not 18 either

# Maybe "Invert Gematria" means the alphabet is reversed?
# Alphabet: a=0, b=1, ..., 25=z, 26=' ', 27=',', 28='.'
# Inverted: a=28, b=27, ..., z=3, ' '=2, ','=1, '.'=0
# Then key=3 shifts by 3?

# OR: the alphabet IS the rune order itself
# plain_pos = cipher_pos (for phonetic pages where the rune sounds spell English)
# "Invert Gematria" with key=3 means: plain_rune_pos = (29 - cipher_pos + 3) % 29
# Then the plain rune is READ PHONETICALLY

print("\n\nTesting Invert Gematria on page 3:")
print("="*60)

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
pages_raw = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(pages_raw) if pt.strip()}

page3_runes = [r for w in PAGES[3] for r in w]

# "Invert Gematria" with key=3
# Try: plain_pos = (29 - cipher_pos + 3) % 29, then read phonetically
PHON = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', '˛x': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', '˛l': 'l',
    '˛n': 'ng', '˛d': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', '˛i': 'io',
}
PHON['ᛉ'] = 'x'
PHON['ᛗ'] = 'm'
PHON['ᛚ'] = 'l'
PHON['ᛝ'] = 'ng'
PHON['ᛞ'] = 'd'
PHON['ᛡ'] = 'io'

key = 3
result_inv = []
for r in page3_runes:
    cp = R2P.get(r, 0)
    pp = (29 - cp + key) % 29
    plain_rune = P2R.get(pp, '?')
    result_inv.append(plain_rune)
inv_text = ''.join(PHON.get(r, '?') for r in result_inv)
print("Invert Gematria (key=3):")
print(inv_text[:80])

# Try: plain_pos = (cipher_pos - key) % 29
result_sub = []
for r in page3_runes:
    cp = R2P.get(r, 0)
    pp = (cp - key) % 29
    plain_rune = P2R.get(pp, '?')
    result_sub.append(plain_rune)
sub_text = ''.join(PHON.get(r, '?') for r in result_sub)
print("\nSubtraction (key=3):")
print(sub_text[:80])

# Try: plain_pos = (cipher_pos + key) % 29
result_add = []
for r in page3_runes:
    cp = R2P.get(r, 0)
    pp = (cp + key) % 29
    plain_rune = P2R.get(pp, '?')
    result_add.append(plain_rune)
add_text = ''.join(PHON.get(r, '?') for r in result_add)
print("\nAddition (key=3):")
print(add_text[:80])

# The correct one for page 3 should produce something close to:
# "somewisdomtheprimesaresacred..."
print("\nExpected:")
print("somewisdomtheprimesaresacredthetotientfunctionissacredallthingsshouldbeencryptedknowt")
