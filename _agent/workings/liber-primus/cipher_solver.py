#!/usr/bin/env python3
"""
Liber Primus Cipher Solver
Dyrne, June 2026
Rediscovering solutions from scratch.
"""

import itertools
from collections import Counter

# The 29 runes used in Liber Primus
# Standard Elder Futhark (24) + 5 extra
RUNES = "ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ"
# Note: This ordering is STANDARD Futhark. The actual Liber Primus ordering may differ.

ENGLISH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# 26 letters + 3 extras = 29 symbols

def rune_to_num(r, alphabet=RUNES):
    try:
        return alphabet.index(r)
    except ValueError:
        return -1

def num_to_rune(n, alphabet=RUNES):
    n = n % 29
    return alphabet[n]

def invert_gematria(text, alphabet=RUNES):
    """Apply invert gematria: each rune -> (29 - rune_value) mod 29"""
    result = []
    for ch in text:
        if ch in alphabet:
            v = rune_to_num(ch, alphabet)
            inv = (29 - v) % 29
            result.append(num_to_rune(inv, alphabet))
        else:
            result.append(ch)
    return ''.join(result)

def shift_cipher(text, shift, alphabet=RUNES):
    """Apply constant shift to each rune"""
    result = []
    for ch in text:
        if ch in alphabet:
            v = rune_to_num(ch, alphabet)
            new_v = (v + shift) % 29
            result.append(num_to_rune(new_v, alphabet))
        else:
            result.append(ch)
    return ''.join(result)

def rune_to_latin(text, alphabet=RUNES, mapping=None):
    """Map runes to Latin letters using a direct substitution"""
    if mapping is None:
        # Default: assume rune position maps to same English letter position
        # This only works if the rune ordering matches
        mapping = {}
        for i, r in enumerate(alphabet):
            if i < 26:
                mapping[r] = ENGLISH[i]
            elif i == 26:
                mapping[r] = ' '
            elif i == 27:
                mapping[r] = '.'
            elif i == 28:
                mapping[r] = ','
    
    result = []
    for ch in text:
        if ch in mapping:
            result.append(mapping[ch])
        elif ch in alphabet:
            result.append('?')
        else:
            result.append(ch)
    return ''.join(result)

def derive_mapping_from_known(cipher_runes, plain_text):
    """
    Given cipher runes and their known plaintext, derive the rune↔letter mapping.
    Returns dict: {rune: letter}
    """
    mapping = {}
    # Clean plaintext to only letters
    plain_clean = ''.join(c for c in plain_text.upper() if c.isalpha())
    
    if len(cipher_runes) != len(plain_clean):
        print(f"WARNING: length mismatch. Runes: {len(cipher_runes)}, Plain: {len(plain_clean)}")
        print(f"  Runes:  {cipher_runes}")
        print(f"  Plain:  {plain_clean}")
        return mapping
    
    for r, p in zip(cipher_runes, plain_clean):
        if r in mapping:
            if mapping[r] != p:
                print(f"CONFLICT: rune '{r}' maps to both '{mapping[r]}' and '{p}'")
        else:
            mapping[r] = p
    
    return mapping

def test_page_06_2_5():
    """
    Verify our understanding using page 0.6.2.5 (ᛞᚩ ᛟᛏᚦᚫ)
    Known: "AN KNOW"
    """
    print("=== Testing Page 0.6.2.5 ===")
    
    # Cipher runes: ᛞᚩ ᛟᛏᚦᚫ
    cipher = "ᛞᚩᛟᛏᚦᚫ"
    plain = "ANKNOW"
    
    mapping = derive_mapping_from_known(cipher, plain)
    print(f"Derived mapping: {mapping}")
    
    # Now test: what if the cipher is simply cipher_rune = (29 - rune_for_letter) mod 29?
    # That would mean: ᛞ = encrypt(A), ᚩ = encrypt(N), etc.
    # And encrypt(x) = (29 - position_of_rune_for_x) mod 29
    
    # Let's see what this tells us about the rune ordering:
    # If ᛞ encrypts A, and A is at rune position P in the "plaintext alphabet",
    # then: position(ᛞ) = (29 - P) mod 29
    # And P is the position of the rune that represents A
    
    # We need: what rune represents each Latin letter?
    # This is the GEMATRIA mapping.
    
    # From known English frequency, common runes in the cipher likely map to common letters
    print()

def frequency_analysis(rune_text):
    """Count rune frequencies - useful for identifying common letters"""
    counts = Counter(rune_text)
    total = sum(counts.values())
    for rune, count in counts.most_common():
        pct = count / total * 100
        print(f"  {rune}: {count} ({pct:.1f}%)")
    return counts

def try_all_substitutions(rune_text):
    """Try all 29 possible invert-gematria shifts"""
    print("=== Trying all substitutions ===")
    for shift in range(29):
        shifted = shift_cipher(rune_text, shift)
        latin = rune_to_latin(shifted)
        # Score by English letter frequency (simple)
        score = english_score(latin)
        print(f"Shift {shift:2d}: {latin[:60]}... (score: {score:.3f})")

def english_score(text):
    """Score how English-like a text is (higher = more English)"""
    freq = {
        'A': 0.0817, 'B': 0.0149, 'C': 0.0278, 'D': 0.0425, 'E': 0.1270,
        'F': 0.0223, 'G': 0.0202, 'H': 0.0609, 'I': 0.0697, 'J': 0.0015,
        'K': 0.0077, 'L': 0.0403, 'M': 0.0241, 'N': 0.0675, 'O': 0.0751,
        'P': 0.0193, 'Q': 0.0010, 'R': 0.0599, 'S': 0.0633, 'T': 0.0906,
        'U': 0.0276, 'V': 0.0098, 'W': 0.0236, 'X': 0.0015, 'Y': 0.0197,
        'Z': 0.0007, ' ': 0.1300
    }
    # Count character frequencies
    text_upper = text.upper()
    counts = Counter(c for c in text_upper if c in freq or c.isalpha())
    total = sum(counts.values())
    if total == 0:
        return 0
    
    # Chi-squared against English frequencies
    score = 0
    for char, expected_pct in freq.items():
        observed = counts.get(char, 0) / total
        expected = expected_pct
        score -= abs(observed - expected)
    
    return score

def build_custom_mapping_from_known_pages():
    """
    Build the complete rune↔letter mapping from ALL confirmed page decodes.
    
    Known confirms from headlines file:
    0.6.2.5:  ᛞᚩ ᛟᛏᚦᚫ → "AN KNOW"
    0.6.2.6:  ᚳᚹᛄ ᛉᛠ ᚷᛠᛗ → "THIS IS OF THE" (need to verify word boundaries)
    0.9.0.0:  ᚢᚪ ᚹᛝᚷᛉᛞᚷ ᛁᛒᛁ ᛇᛏᛒᛁᚣ → "OF AND THE FOR"
    0.10.1.0: ᛞᛇ ᛉᚳᚠᛁᚪᚹᚻᚷ → "AN EPIPHANY"
    """
    known_pairs = [
        ("ᛞᚩ", "AN"),
        ("ᛟᛏᚦᚫ", "KNOW"),
        ("ᚢᚪ", "OF"),
        ("ᛞᛇ", "AN"),
        ("ᛉᚳᚠᛁᚪᚹᚻᚷ", "EPIPHANY"),
    ]
    
    mapping = {}
    for runes, plain in known_pairs:
        p = derive_mapping_from_known(runes, plain)
        mapping.update(p)
    
    print("=== Combined Mapping ===")
    for rune, letter in sorted(mapping.items(), key=lambda x: x[1]):
        print(f"  {rune} → {letter}")
    print(f"Total mappings: {len(mapping)}")
    print(f"Unmapped letters: {set(ENGLISH) - set(mapping.values())}")
    
    return mapping

if __name__ == "__main__":
    test_page_06_2_5()
    print()
    mapping = build_custom_mapping_from_known_pages()
