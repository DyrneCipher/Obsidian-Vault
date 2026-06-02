#!/usr/bin/env python3
"""
STATISTICAL APPROACH: Use known plaintext pages to calibrate the cipher system,
then apply to unknown pages.

Key assumption: All pages use the SAME cipher system, just with different keys.
The known phonetic pages tell us the plaintext for those pages.
By comparing ciphertext (runes) with plaintext (English), we can deduce
how the cipher works.

Approach:
1. For known pages, we have both cipher (runes) and plain (English)
2. Compute the relationship between rune positions and English letters
3. This gives us the "base cipher alphabet"
4. For unknown pages, the cipher alphabet is shifted by some key
5. Try all 29 possible shifts and find the one that produces English
"""
import re, math
from collections import Counter

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

PHON = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', 'ᛡ': 'io',
}

def phon_simplify(text):
    """Simplify multi-char phonetic values to single chars"""
    text = text.replace('th', 'T').replace('ng', 'N').replace('eo', 'E')
    text = text.replace('ae', 'A').replace('oe', 'O').replace('ea', 'X')
    text = text.replace('io', 'I')
    return text

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

# KNOWN PLAINTEXT for phonetic page 3
# From the phonetic reading (simplified to single chars):
# Runes: ᛋ ᚩ ᛗ ᛖ | ᚹ ᛁ ᛋ ᛞ ᚩ ᛗ | ᚦ ᛖ | ᛈ ᚱ ᛁ ᛗ ᛖ ᛋ | ...
# Phon:  s  o  m  e | w  i  s  d  o  m | t  e | p  r  i  m  e  s | ...
# Plain: s  o  m  e | w  i  s  d  o  m | t  h | p  r  i  m  e  s | ...

# The mapping is: rune → phonetic value → English letter
# For single-char phonetic values: the rune IS the letter
# For multi-char: the first char of the phonetic value is the letter

# But this means the "cipher" for phonetic pages is just:
# Write English using runes whose sounds correspond to the letters
# This is NOT a cipher — it's a phonetic writing system!

# For the non-phonetic pages, the cipher MUST be different.
# What if it's: English letter → rune at position (letter_index + key) mod 29?

# In other words: the cipher alphabet is the 29 runes, and each English
# letter maps to a rune at a specific position. The key shifts this mapping.

# To decode: for each rune, find its position in the cipher alphabet,
# subtract the key, and that gives us the English letter position.

# This is a simple substitution where key_rune determines the offset.

# Let me verify this works for the known phonetic pages.
# For page 3 (which needs no shift), the mapping would be:
# Position in RUNES → letter at same position in alphabet

# But we only have 29 runes and 26 letters. Which 26 of the 29 runes
# correspond to letters? And what do the extra 3 mean?

# From the phonetic reading, we know:
# ᚠ never appears in page 3 (because 'f' is not in the text "som ewisdom...")
# Wait, let me check which runes DO appear

page3_runes = [r for w in PAGES[3] for r in w]
page3_phon = ''.join(PHON.get(r, '') for r in page3_runes)

print("Page 3 analysis:")
print("Runes:", ''.join(page3_runes[:30]))
print("Phonetic:", page3_phon[:50])
print("Unique runes in page 3:", set(page3_runes))

# Which RUNES are NOT used in page 3?
unused = set(RUNES) - set(page3_runes)
print("Runes NOT in page 3:", unused)

# Count each rune in page 3
rf = Counter(page3_runes)
print("\nRune frequencies in page 3:")
for r, c in rf.most_common():
    print(f"  {r} ({PHON[r]}): {c}")

# The 29 Cicada runes include 3 that might be unused in phonetic text
# or might serve as nulls/spaces/punctuation
# From the unused set, these could be the "extra" characters

print("\n\nTHESIS:")
print("The Cicada 29-rune alphabet encodes English using a simple substitution.")
print("26 runes map to A-Z, 3 runes are nulls/spaces/punctuation.")
print("For phonetic pages, the mapping happens to match Anglo-Saxon sounds.")
print("For non-phonetic pages, the mapping is SHIFTED by a key specific to that page.")
print("The key is a number 0-28 (the position of the key rune in the alphabet).")
print("To decode: plain_pos = (cipher_rune_pos - key) mod 29")
print("If plain_pos >= 26, it's a space or punctuation.")

# Now the question is: which 26 runes map to A-Z?
# And what is the correct mapping order?

# For phonetic page 3, the mapping from rune to letter is:
# ᛋ→s, ᚩ→o, ᛗ→m, ᛖ→e, ᚹ→w, ᛁ→i, ᛞ→d, ᚦ→t, ᚱ→r, ᚳ→a(?), ...

# But wait — ᚳ phonetically is 'c', but in "sacred" the 'c' sound uses... 
# Let me check: s-a-c-r-e-d → ᛋ-ᚪ-ᚳ-᱁-ᛖ-ᛞ
# Actually let me spell out "sacred" from page 3

# From the decoded text: "sacred" appears after "primes are"
# In runes: let me find it

# "the primes are sacred the"
# Looking at the rune sequence for words after "primes are":
page3_words = PAGES[3]
for i, w in enumerate(page3_words):
    phon = ''.join(PHON.get(r, '?') for r in w)
    if 'sac' in phon or 'sacr' in phon:
        print(f"Word {i}: {w} → {phon}")
        for j, r in enumerate(w):
            print(f"  Rune {j}: {r} ({PHON[r]})")

# Also check "all" and "should"
for i, w in enumerate(page3_words):
    phon = ''.join(PHON.get(r, '?') for r in w)
    if phon in ['all', 'should', 'the', 'primes']:
        print(f"Word {i}: {w} → {phon} (runes: {'-'.join(w)})")
