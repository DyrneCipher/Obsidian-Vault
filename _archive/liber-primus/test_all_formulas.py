#!/usr/bin/env python3
"""Test invert gematria and multiplicative cipher on page 3"""
import re, math

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
pages_raw = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(pages_raw) if pt.strip()}

def get_flat(pn):
    result = []
    for w in PAGES.get(pn, []):
        for r in w:
            result.append(r)
    return result

page3_runes = get_flat(3)
expected = "somewisdomtheprimesaresacredthetotientfunctionissacredallthingsshouldbeencryptedknowthis"

# Test 1: Invert Gematria with all keys
print("=" * 60)
print("TEST 1: Invert Gematria (28 - cipher_pos + key) % 29")
print("=" * 60)
for k in range(29):
    result = []
    for r in page3_runes:
        cp = R2P.get(r, 0)
        pp = (28 - cp + k) % 29
        if pp < 26:
            result.append(chr(ord('a') + pp))
        elif pp == 26:
            result.append(' ')
        elif pp == 27:
            result.append(',')
        else:
            result.append('.')
    text = ''.join(result)
    matches = sum(1 for a, b in zip(text, expected) if a == b)
    if matches > 35:
        print(f"  key={k}: {matches}/104 matches")
        print(f"    Got:      {text[:60]}")
        print(f"    Expected: {expected[:60]}")

# Test 2: Affine cipher (a*cipher_pos + b) % 29
print("\n" + "=" * 60)
print("TEST 2: Affine cipher (a*cipher + b) mod 29")
print("=" * 60)
for a in range(1, 29):
    if math.gcd(a, 29) != 1:
        continue
    # Find modular inverse of a
    for inv_a in range(1, 29):
        if (a * inv_a) % 29 == 1:
            break
    for b in range(29):
        result = []
        for r in page3_runes:
            cp = R2P.get(r, 0)
            pp = (inv_a * (cp - b)) % 29
            if pp < 26:
                result.append(chr(ord('a') + pp))
            elif pp == 26:
                result.append(' ')
            elif pp == 27:
                result.append(',')
            else:
                result.append('.')
        text = ''.join(result)
        matches = sum(1 for a_ch, b_ch in zip(text, expected) if a_ch == b_ch)
        if matches > 50:
            print(f"  a={a}, b={b}: {matches}/104 matches")
            print(f"    {text[:60]}")

# Test 3: Simple substitution where rune_pos maps directly to letter_pos
# but with different orderings
print("\n" + "=" * 60)
print("TEST 3: Direct rune_pos → letter_pos with offset")
print("=" * 60)
for offset in range(29):
    result = []
    for r in page3_runes:
        cp = R2P.get(r, 0)
        lp = (cp + offset) % 29
        if lp < 26:
            result.append(chr(ord('a') + lp))
        elif lp == 26:
            result.append(' ')
        elif lp == 27:
            result.append(',')
        else:
            result.append('.')
    text = ''.join(result)
    matches = sum(1 for a, b in zip(text, expected) if a == b)
    if matches > 50:
        print(f"  offset={offset}: {matches}/104 matches")
        print(f"    {text[:60]}")

print("\nDone.")
