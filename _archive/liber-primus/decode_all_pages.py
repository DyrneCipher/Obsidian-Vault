#!/usr/bin/env python3
"""
LIBER PRIMUS — COMPREHENSIVE PAGE DECODER
Dyrne, June 2026

Approach for each page:
1. First try PHONETIC reading (works for pages 3, 8, 9, 10, 11, 14)
2. If phonetic fails, try SHIFT cipher (all 29 possible shifts)
3. If shift fails, try POLYALPHABETIC with known keys
4. For fully unknown pages, use pattern analysis

Documents each attempt and result.
"""

import re
from collections import Counter

# ================================================================
# RUNE SYSTEM
# ================================================================

# 29-character Cicada alphabet (Elder Futhark + Anglo-Saxon extensions)
RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
RUNE_TO_POS = {r: i for i, r in enumerate(RUNES)}
POS_TO_RUNE = {i: r for i, r in enumerate(RUNES)}

# Anglo-Saxon phonetic values
RUNE_PHONETIC = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', 'ᛡ': 'io',
}

# Master transcription
with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

# Keys from keys.txt:
# 0.0 = Substitution. Invert Gematria.  (English text)
# 0.1 = Polyalphabetic. Key: divinity
# 0.2 = Substitution.
# 0.3 = Substitution. Invert Gematria. Key: 3
# 0.4 = Substitution.
# 0.5 = Substitution.
# 0.6 = Substitution.
# 0.7 = -
# 0.8 = -
# 0.9 = -
# 0.10 = -
# 0.11 = -
# 0.12 = -
# 0.13 = -
# 0.14 = -
# 0.15 = -
# 0.16 = Polyalphabetic. Key: f(n)=phi(n) for primes

# Page-to-index mapping (approximate, from structure):
# The 74 transcription pages roughly correspond to the physical pages
# confirmed_phases = {3, 8, 9, 10, 11, 14}  # Phonetic works

def phonetic_decode(word):
    return ''.join(RUNE_PHONETIC.get(r, '?') for r in word)

def score_english(text):
    """How English-like is this text?"""
    text_upper = text.upper()
    score = 0
    common = {
        'THE': 5, 'AND': 4, 'OF': 3, 'TO': 3, 'A': 1, 'IN': 2, 'IS': 2,
        'IT': 2, 'FOR': 3, 'THAT': 4, 'WAS': 3, 'ON': 2, 'ARE': 3, 'BE': 2,
        'HAVE': 4, 'WITH': 3, 'WILL': 3, 'NOT': 3, 'THIS': 3, 'BUT': 2,
        'THEY': 3, 'FROM': 3, 'OR': 2, 'AN': 2, 'AT': 2, 'BY': 2, 'AS': 2,
        'WERE': 3, 'WHICH': 3, 'THEIR': 3, 'ONE': 2, 'ALL': 2, 'BEEN': 3,
        'CAN': 2, 'WHO': 2, 'IF': 2, 'MAY': 2, 'SO': 1, 'NO': 1, 'WE': 2,
        'HE': 1, 'SHE': 2, 'SAY': 2, 'MAN': 2, 'MANY': 3, 'EACH': 3,
        'MAKE': 3, 'LIKE': 3, 'INTO': 3, 'HIS': 2, 'YOUR': 3, 'WAY': 2,
        'ABOUT': 3, 'THEM': 2, 'THEN': 3, 'SOME': 3, 'COULD': 3, 'WHEN': 2,
        'WHAT': 3, 'MORE': 2, 'KNOW': 3, 'TAKE': 3, 'JUST': 2, 'YEAR': 2,
        'ALSO': 2, 'BACK': 2, 'AFTER': 3, 'WELL': 2, 'MOST': 2, 'GIVEN': 3,
        'SHALL': 3, 'FIND': 2, 'FIRST': 3, 'EVERY': 3, 'SINCE': 3,
        'DIVINE': 4, 'LOSS': 3, 'TRUTH': 3, 'SOUL': 3, 'PATH': 3, 'WISDOM': 4,
        'THING': 3, 'THAN': 2, 'GOD': 2, 'LIFE': 3, 'DEATH': 3, 'MEN': 2,
        'THY': 2, 'THEE': 2, 'THOU': 2, 'UNTO': 3, 'HATH': 3, 'DOTH': 3,
        'SHALT': 3, 'ART': 2, 'SOME': 3, 'WISDOM': 4, 'PRIMES': 4,
    }
    for word, weight in common.items():
        score += text_upper.count(word) * weight
    return score

def decode_phonetic(page_num):
    """Try phonetic decoding"""
    words = PAGES.get(page_num, [])
    decoded = [phonetic_decode(w) for w in words]
    return ' '.join(decoded)

def try_all_shifts(page_num):
    """Try all 29 possible shift values, return best result"""
    words = PAGES.get(page_num, [])
    flat_runes = []
    for w in words:
        for r in w:
            flat_runes.append(r)
    
    if not flat_runes:
        return None
    
    best_score = 0
    best_shift = 0
    best_text = ''
    
    for shift in range(29):
        # Apply shift to rune positions
        shifted_positions = [(RUNE_TO_POS.get(r, 0) + shift) % 29 for r in flat_runes]
        
        # Map positions to English letters (position 0=A, 1=B, etc.)
        # Most common position → E, etc.
        pos_freq = Counter(shifted_positions)
        pos_by_freq = [p for p, _ in pos_freq.most_common()]
        eng_order = 'ETAOINSHRDLCUMWFGYPBVKJXQZ'
        
        pos_to_letter = {}
        for i, pos in enumerate(pos_by_freq):
            if i < 26:
                pos_to_letter[pos] = eng_order[i]
            else:
                pos_to_letter[pos] = ' '
        
        decoded = ''.join(pos_to_letter.get(p, '?') for p in shifted_positions)
        score = score_english(decoded)
        
        if score > best_score:
            best_score = score
            best_shift = shift
            best_text = decoded
    
    return best_shift, best_score, best_text

def polyalphabetic_decode(page_num, key_word):
    """Try polyalphabetic decryption with a known key word"""
    words = PAGES.get(page_num, [])
    flat_runes = []
    word_boundaries = [0]
    for w in words:
        for r in w:
            flat_runes.append(r)
        word_boundaries.append(len(flat_runes))
    
    if not flat_runes:
        return None
    
    # Convert key word to shift values
    key_shifts = [RUNE_TO_POS.get(r, 0) for r in key_word]
    if not key_shifts:
        return None
    
    # Apply polyalphabetic shift
    shifted_positions = []
    for i, rune in enumerate(flat_runes):
        r_pos = RUNE_TO_POS.get(rune, 0)
        k = key_shifts[i % len(key_shifts)]
        # Try: plain = (cipher + key) mod 29
        pp = (r_pos + k) % 29
        shifted_positions.append(pp)
    
    # Map to English
    pos_freq = Counter(shifted_positions)
    pos_by_freq = [p for p, _ in pos_freq.most_common()]
    eng_order = 'ETAOINSHRDLCUMWFGYPBVKJXQZ'
    pos_to_letter = {}
    for i, pos in enumerate(pos_by_freq):
        pos_to_letter[pos] = eng_order[i] if i < 26 else ' '
    
    decoded = ''.join(pos_to_letter.get(p, '?') for p in shifted_positions)
    return decoded

def polyalphabetic_decode_vigenere(page_num, key_word):
    """
    Try Vigenere-style decryption where:
    cipher_rune_pos = (plain_rune_pos + key_rune_pos) mod 29
    → plain_rune_pos = (cipher_rune_pos - key_rune_pos) mod 29
    
    But we need to know the Cicada alphabet ordering to map positions → English.
    Without that, try phonetic reading after the Vigenere step.
    """
    words = PAGES.get(page_num, [])
    flat_runes = []
    for w in words:
        for r in w:
            flat_runes.append(r)
    
    key_positions = [RUNE_TO_POS.get(r, 0) for r in key_word]
    if not key_positions:
        return None
    
    # Apply Vigenere decryption (subtract key)
    plain_positions = []
    for i, rune in enumerate(flat_runes):
        c_pos = RUNE_TO_POS.get(rune, 0)
        k = key_positions[i % len(key_positions)]
        p_pos = (c_pos - k) % 29
        plain_positions.append(p_pos)
    
    # Convert positions back to runes (using Cicada alphabet order)
    plain_runes = [POS_TO_RUNE.get(p, '?') for p in plain_positions]
    
    # Try phonetic reading of the decrypted runes
    text = ''
    for r in plain_runes:
        text += RUNE_PHONETIC.get(r, '?')
    
    return text

# ================================================================
# MAIN DECODING LOOP
# ================================================================

print("=" * 70)
print("LIBER PRIMUS — SYSTEMATIC DECODING OF ALL PAGES")
print("=" * 70)

CONFIRMED_PHONETIC_PAGES = {3, 8, 9, 10, 11, 14}

for page_num in sorted(PAGES.keys()):
    words = PAGES[page_num]
    if not words:
        continue
    
    flat_count = sum(len(w) for w in words)
    
    # Method 1: Phonetic
    phon_text = decode_phonetic(page_num)
    phon_score = score_english(phon_text)
    
    # Method 2: Best shift
    shift_result = try_all_shifts(page_num)
    if shift_result:
        best_shift, shift_score, shift_text = shift_result
    else:
        best_shift, shift_score, shift_text = 0, 0, ''
    
    # Method 3: Polyalphabetic with key "divinity" (for page 1)
    div_text = polyalphabetic_decode_vigenere(page_num, 'divinity')
    div_score = score_english(div_text) if div_text else 0
    
    # Determine best method
    best_method = 'phonetic'
    best_text = phon_text
    best_score = phon_score
    
    if shift_score > best_score:
        best_method = f'shift_{best_shift}'
        best_text = shift_text
        best_score = shift_score
    
    if div_score > best_score:
        best_method = 'divinity_key'
        best_text = div_text
        best_score = div_score
    
    # Only report pages with interesting content
    if best_score > 20 or page_num in CONFIRMED_PHONETIC_PAGES:
        print(f"\n--- Page {page_num} ({len(words)} words, {flat_count} runes) ---")
        print(f"  Method: {best_method} (score={best_score})")
        
        # Reformat text into readable lines
        display_text = best_text if best_method != 'phonetic' else phon_text
        print(f"  Phonetic (score={phon_score}):")
        
        # Show wrapped phonetic text
        phon_words = phon_text.split()
        line = ''
        for w in phon_words:
            if len(line) + len(w) + 1 > 90:
                print(f"    {line}")
                line = w
            else:
                line = (line + ' ' + w).strip()
        if line:
            print(f"    {line}")
        
        if best_method != 'phonetic' and best_score > phon_score:
            print(f"  Best decode ({best_method}, score={best_score}):")
            for i in range(0, len(best_text), 90):
                print(f"    {best_text[i:i+90]}")
