#!/usr/bin/env python3
"""
Liber Primus — Full Cipher Solver v3
Rediscovering the rune alphabet ordering from confirmed decodes.
Dyrne, June 2026
"""

import re
from collections import Counter
import os

# The complete runic alphabet (29 characters)
# From our corpus we found 32 rune-like chars. 3 appear to be delimiters.
# Standard 24 Elder Futhark + extras used by Cicada

# The 32 unique runes found in the corpus:
ALL_RUNES = "ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛌᛒᛖᛗᛚᛜᛝᛞᛟᛠᛡᛮ"

# Rune-like delimiters/unicode (not part of the 29-char alphabet):
# ᛄ (ᛄ) — looks like a separator/dot
# ᛌ (ᛌ) — looks like a separator
# ᛮ (ᛮ) — rare, possibly a special character

# The 29-rune Cicada alphabet (excluding obvious separators):
# Standard 24: ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛇᛈᛉᛋᛒᛖᛗᛚᛜᛞᛟ
# Plus: ᛡ ᚣ ᛠ  (3 extra)
# We need 2 more from: ᚪ ᚫ ᛄ ᛌ ᛝ ᛮ
# ᚪ and ᚫ appear very frequently — they're part of the alphabet
# ᛝ also appears frequently

# Most likely 29: ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛇᛈᛉᛋᛒᛖᛗᛚᛜᛞᛟ + ᛡ ᚣ ᛠ ᚪ ᚫ ᛝ
# That's 30. Need to identify the 29.

# Let me use the confirmed decodes to figure out the Cicada ordering.
# The "Key" values tell us which rune number = which English letter.

# From the headlines file:
# Page 0.6.2.5: ᛞᚩ = "AN" with Key 1,6 / Invert 28,23
# Page 0.6.2.5: ᛟᛏᚦᚫ = "KNOW" with Key 12,22,1,11 / Invert 17,7,28,18

# CRITICAL INSIGHT: The "Key" is the PLAINTEXT position in the 29-alphabet.
# The "Invert" is the CIPHER position in the 29-alphabet.
# Relationship: Key + Invert = 29 (or 0 mod 29)

# So:
# A has position 1 in the Cicada 29-rune alphabet
# N has position 6 (first occurrence) and 22 (second occurrence) — WAIT

# Two different positions for N? That contradicts a 1:1 alphabet.
# Unless N really does appear at TWO positions (the alphabet maps multiple runes to same letter).

# NO — the standard approach: the Cicada alphabet maps runes 0-28 to letters A-Z + extras.
# A rune at Cicada-position X = English letter at position X.

# If A is at position 1, and O is at position 1, then A=O. Impossible.

# RE-READING the headlines more carefully...
# 0.6.2.5: headline rune ᛞ with invert 28 = A?
# 0.6.2.5: headline rune ᚠ with invert 28 = O? (from divinity page)

# Same Invert value (28) giving different letters means:
# The CIPHER RUNE itself matters, not just the Invert value.

# Theory: plain_rune = (cipher_rune_value + invert_shift) mod 29
# where "Invert" IS the shift amount.

# cipher rune ᛞ with shift 28 → (pos(ᛞ) + 28) mod 29 = A
# cipher rune ᚠ with shift 28 → (pos(ᚠ) + 28) mod 29 = O

# If pos(ᛞ) + 28 ≡ pos(A) mod 29, and pos(ᚠ) + 28 ≡ pos(O) mod 29
# Then pos(A) - pos(O) ≡ pos(ᛞ) - pos(ᚠ) mod 29
# If pos(A) = 0 (first position), then pos(O) = pos(ᚠ) - pos(ᛞ) mod 29

# In standard Futhark: pos(ᚠ) = 0, pos(ᛞ) = 22
# So pos(O) = 0 - 22 = -22 ≡ 7 mod 29
# That would put O at position 7 in the Cicada alphabet.

# In standard Futhark, position 7 = ᚹ (wunjo)
# ᚹ doesn't normally represent O... but in the Cicada custom ordering, it might.

# Let me collect enough constraints to solve the complete mapping.

KNOWN_DECODES = [
    # (cipher_rune, invert_value, plaintext_letter)
    # From page 0.6.2.5: ᛞᚩ = "AN"
    ('ᛞ', 28, 'A'),
    ('ᚩ', 23, 'N'),
    # From page 0.6.2.5: ᛟᛏᚦᚫ = "KNOW"
    ('ᛟ', 17, 'K'),
    ('ᛏ', 7, 'N'),   # Second N — same letter, possibly different path
    ('ᚦ', 28, 'O'),  # Same invert as A above — proves polyalphabetic!
    ('ᚫ', 18, 'W'),
    # From page 0.6.2.6: ᚳᚹᛄ → "IS" (2 runes for 2 letters?) 
    # Actually re-reading: 0.6.2.6 headline is ᚳᚹᛄ ᛉᛠ ᚷᛠᛗ → "THIS | IS | OF THE"
    # That's 6 rune words / 3 English words
    # THIS IS OF THE = 4 words... let me re-check
    
    # From 0.9.0.0: ᚢᚪ = "OF" (confirmed)
    ('ᚢ', 5, 'O'),   # Invert 5 for first word's first letter
    ('ᚪ', 24, 'F'),  # Invert 24 for first word's second letter
    
    # From page 0.10.1.0: ᛞᛇ = "AN" (CONFIRMED "AN" again!)
    ('ᛇ', 3, 'N'),   # Invert 3
    
    # From page 0.10.1.0: ᛉᚳ��ᛁᚪᚹᚻᚷ = "EPIPHANY"
    ('ᛉ', 8, 'E'),
    ('ᚳ', 21, 'P'),
    ('ᚠ', 19, 'I'),
    ('ᛁ', 13, 'P'),
    ('ᚪ', 17, 'H'),  # Already mapped to F — CONFLICT! Unless polyalphabetic context
    ('ᚹ', 20, 'A'),  # New mapping for ᚹ
    ('ᚻ', 9, 'N'),   # New mapping for ᚻ
    ('ᚷ', 25, 'Y'),
]

def solve_cicada_alphabet():
    """
    Use the known decode constraints to determine the Cicada rune ordering.
    
    The cipher system:
    plaintext_rune_pos = (cipher_rune_pos + invert_shift) mod 29
    
    But we don't know cipher_rune_pos without the Cicada ordering.
    
    Alternative: Maybe the Cicada rune ordering IS the standard Futhark + extras,
    and the invert is applied differently.
    
    Let me assume Cicada ordering = standard Futhark (0-23) + extras (24-28).
    
    Standard: ᚠ(0) ᚢ(1) ᚦ(2) ᚩ(3) ᚱ(4) ᚲ(5) ᚷ(6) ᚹ(7) ᚺ(8) ᚾ(9)
              ᛁ(10) ᛃ(11) ᛇ(12) ᛈ(13) ᛉ(14) ᛋ(15) ᛏ(16) ᛒ(17) ᛖ(18) ᛗ(19)
              ᛚ(20) ᛜ(21) ᛞ(22) ᛟ(23)
    Extras:   ᛡ(24) ᚣ(25) ᛠ(26) ᚪ(27) ᚫ(28) ᛝ(29=0?)
    
    Wait, that's 30 characters for 29 positions.
    Let me reconsider which 5 are extras.
    """
    
    # First let's verify the Alphabet is exactly 29 with the correct extras
    # Standard 24 (positions 0-23):
    standard24 = "ᚠᚢᚦᚩᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛋᛏᛒᛖᛗᛚᛜᛞᛟ"
    # But ᚩ isn't in position 3 of Elder Futhark — it's ᚨ (ansuz). 
    # ᛃ (jera) is also not in standard Elder Futhark position 11.
    # Elder Futhark has 24 runes. Standard order:
    elder = "ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ"
    # 24 runes: 0-23
    
    # Cicada's extras (determined from corpus):
    extras = "ᛡᚣᛠ"  # 3 extras found
    # Need 2 more from: ᚪ ᚫ ᛝ
    # The headlines confirm ᚪ and ᚫ appear in words (they get decoded to F and H etc)
    # ᛝ also appears. 
    # So likely: extras = ᛡ ᚣ ᛠ ᚪ ᚫ (5 extras) → 29 total
    # ᛝ would be one of the standard 24, not extra.
    
    # Wait — ᛝ (ingwaz) IS in standard Elder Futhark.
    # Let me re-list the 24 standard:
    elder24 = list("ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ")
    print(f"Standard Elder Futhark: {len(elder24)} runes")
    print(''.join(elder24))
    
    # Which runes in our corpus are NOT in standard Futhark?
    extras_found = set(ALL_RUNES) - set(elder24)
    print(f"\nExtra runes (not in standard 24): {extras_found}")
    print(f"Count: {len(extras_found)}")
    
    # The extras should be exactly 5 for a total of 29.
    # If we found more than 5, some are separators/errors.
    
    return elder24, extras_found

def verify_ordering():
    """
    Once we identify the 29-character Cicada alphabet,
    verify that the known decodes are consistent.
    """
    print("\n=== Cicada Alphabet Candidates ===")
    
    # The 24 standard Futhark runes
    standard = "ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ"
    
    # From the headlines file, the Key values go up to 26 (from page 0.1 divinity key).
    # 23,10,1,10,9,10,16,26 — so the max rune number is 26.
    # With 0-indexing, that's positions 0-26 = 27 characters... 
    # but we know there are 29.
    # The "26" could be 0-indexed position 26 = 27th character.
    # And positions 27, 28 would be the remaining 2.
    
    # Actually, the numbers might be 1-indexed! 
    # If so: 1-29 maps to positions 0-28. Max value = 29.
    # But the headlines show max 26 (from divinity) and 28 (from various "invert" values).
    # If invert = 29 - key, and max key = some value, then max invert = 29 - min_key.
    # Key values start at 0: "Key: 0,0 / Invert: 0,0" for some words → 0+0=0, not 29.
    # So 0 is a valid value, suggesting 0-indexed with 29 chars (0-28).
    
    # The "Invert" column shows values up to 28. This matches 0-indexed with mod 29.
    # Key + Invert = 29 for most entries, but = 0 when both are 0.
    # So the formula is: (key + invert) mod 29 = 0
    # OR: invert = (29 - key) mod 29, where mod 29 gives 0-28 and 29→0
    
    print("Verifying: Key + Invert ≡ 0 (mod 29)")
    
    test_pairs = [
        (1, 28), (6, 23), (12, 17), (22, 7), (1, 28), (11, 18),
        (19, 10), (21, 8), (5, 24), (3, 26), (22, 7),
        (0, 0),  # From "DO" decode
        (25, 4), (24, 5), (17, 12), (20, 9),
        (26, 3), (4, 25), (10, 19), (23, 6), (13, 16), (16, 13),
    ]
    
    for k, i in test_pairs:
        total = (k + i) % 29
        if total != 0:
            print(f"  FAIL: Key={k}, Invert={i}, sum mod 29 = {total}")
        else:
            print(f"  OK: Key={k}, Invert={i}, sum = {k+i}")

def extract_all_constraints():
    """
    Parse the headlines file to extract ALL cipher↔plain constraints.
    This data lets us solve for the complete rune ordering.
    """
    print("\n=== Extracting All Constraints ===")
    
    headlines_path = "liber-primus__translation/liber-primus__known-plain-text--headlines.txt"
    with open(headlines_path, 'r') as f:
        content = f.read()
    
    # Parse format: rune_line, then plaintext, then Key:, then Invert:
    lines = content.split('\n')
    
    constraints = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # Look for rune-only lines (headlines)
        runes_in_line = re.findall(r'[ᚠ-᛿]', line)
        non_runes = re.sub(r'[ᚠ-᛿\s]', '', line)
        
        if runes_in_line and not non_runes:
            # This is a rune headline line
            rune_text = ''.join(runes_in_line)
            
            # Next non-empty line should be English
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i >= len(lines):
                break
            english_text = lines[i].strip()
            
            # Skip separator lines
            if english_text.startswith('---'):
                i += 1
                continue
            
            # Next should be "Key:" line
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i >= len(lines):
                break
            key_line = lines[i].strip()
            
            # Get Key values
            key_match = re.search(r'Key:\s*([\d,]+)', key_line)
            if not key_match:
                i += 1
                continue
            
            # Might have multiple "Key:" on same line (for multiple words)
            # Look at next line too which might have more keys or "Invert:"
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i >= len(lines):
                break
            invert_line = lines[i].strip()
            
            # Also check for more Key: entries on this line
            all_keys_text = key_line + ' ' + invert_line
            all_keys = re.findall(r'Key:\s*([\d,]+)', all_keys_text)
            all_inverts = re.findall(r'Invert:\s*([\d,]+)', all_keys_text)
            
            constraints.append({
                'runes': rune_text,
                'english': english_text,
                'keys': all_keys,
                'inverts': all_inverts,
            })
        
        i += 1
    
    print(f"Found {len(constraints)} constraint sets")
    for c in constraints[:5]:
        print(f"  Runes: {c['runes']}")
        print(f"  English: {c['english']}")
        print(f"  Keys: {c['keys']}")
        print(f"  Inverts: {c['inverts']}")
        print()
    
    return constraints

if __name__ == "__main__":
    standard, extras = solve_cicada_alphabet()
    verify_ordering()
    print()
    
    try:
        constraints = extract_all_constraints()
    except FileNotFoundError as e:
        print(f"File error: {e}")
        constraints = []
