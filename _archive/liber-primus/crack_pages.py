#!/usr/bin/env python3
"""
LIBER PRIMUS — ATTEMPTING TO CRACK SIMPLE-SUBSTITUTION PAGES
From scratch. No peeking at solutions.
"""
import re
from collections import Counter

# Load pages
def load_pages():
    with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
        content = f.read()
    pages_raw = content.split('%')[1:]
    pages = {}
    for i, page_text in enumerate(pages_raw):
        if page_text.strip():
            pages[i] = re.findall(r'[ᚠ-᛿]+', page_text)
    return pages

pages = load_pages()
SEPARATORS = set('ᛄᛌ')

# 29-character Cicada alphabet
ALPHABET = list("ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ")
assert len(ALPHABET) == 29

# English letter frequencies (A-Z)
ENGLISH_FREQ = {
    'A': 8.167, 'B': 1.492, 'C': 2.782, 'D': 4.253, 'E': 12.702,
    'F': 2.228, 'G': 2.015, 'H': 6.094, 'I': 6.966, 'J': 0.153,
    'K': 0.772, 'L': 4.025, 'M': 2.406, 'N': 6.749, 'O': 7.507,
    'P': 1.929, 'Q': 0.095, 'R': 5.987, 'S': 6.327, 'T': 9.056,
    'U': 2.758, 'V': 0.978, 'W': 2.360, 'X': 0.150, 'Y': 1.974,
    'Z': 0.074
}

def get_rune_freq(page_runes):
    """Get rune frequency distribution"""
    flat = []
    for word in page_runes:
        for rune in word:
            if rune not in SEPARATORS:
                flat.append(rune)
    return Counter(flat)

def chi_squared_vs_english(rune_freq, mapping):
    """Score a mapping by comparing resulting letter frequencies to English"""
    total = sum(rune_freq.values())
    if total == 0:
        return float('inf')
    
    # Apply mapping
    letter_freq = Counter()
    for rune, count in rune_freq.items():
        letter = mapping.get(rune)
        if letter:
            letter_freq[letter] += count
    
    # Chi-squared against English
    chi_sq = 0
    for letter, expected_pct in ENGLISH_FREQ.items():
        observed = letter_freq.get(letter, 0) / total * 100
        expected = expected_pct
        if expected > 0:
            chi_sq += (observed - expected) ** 2 / expected
    
    return chi_sq

def try_frequency_mapping(page_runes):
    """
    Simple approach: sort runes by frequency, map to English letters by frequency order.
    This gives a first approximation that can be refined.
    """
    freq = get_rune_freq(page_runes)
    total = sum(freq.values())
    
    # Sort runes by frequency (most common first)
    runes_sorted = [r for r, _ in freq.most_common()]
    
    # Sort English letters by frequency (most common first)
    letters_sorted = [l for l, _ in sorted(ENGLISH_FREQ.items(), key=lambda x: -x[1])]
    
    # Direct mapping: most common rune → E, second → T, etc.
    mapping = {}
    for i, rune in enumerate(runes_sorted):
        if i < len(letters_sorted):
            mapping[rune] = letters_sorted[i]
    
    return mapping, freq

def apply_mapping(page_runes, mapping):
    """Apply a rune→letter mapping to a page"""
    result_lines = []
    for word in page_runes:
        decoded = ''
        for rune in word:
            if rune in SEPARATORS:
                decoded += ' '
            elif rune in mapping:
                decoded += mapping[rune]
            else:
                decoded += '?'
        result_lines.append(decoded)
    return result_lines

def score_english(text):
    """Score how English-like a text is"""
    text_upper = text.upper()
    
    # Common English words to look for
    common_words = ['THE', 'AND', 'OF', 'TO', 'A', 'IN', 'IS', 'IT', 'FOR',
                    'THAT', 'WAS', 'ON', 'ARE', 'BE', 'HAVE', 'WITH', 'WILL',
                    'NOT', 'THIS', 'BUT', 'THEY', 'FROM', 'BY', 'OR', 'AN',
                    'WERE', 'WHICH', 'THEIR', 'ONE', 'ALL', 'BEEN', 'CAN',
                    'WHO', 'IF', 'MAY', 'WILL', 'SO', 'NO', 'WE', 'HE', 'SHE',
                    'SAY', 'MAN', 'MANY', 'EACH', 'MAKE', 'LIKE', 'INTO', 'HIS',
                    'YOUR', 'WAY', 'ABOUT', 'THEM', 'THEN', 'COME', 'SOME',
                    'COULD', 'WHEN', 'WHAT', 'MORE', 'KNOW', 'TAKE', 'PEOPLE',
                    'JUST', 'YEAR', 'ALSO', 'BACK', 'AFTER', 'WELL', 'MOST',
                    'GIVEN', 'SHALL', 'FIND', 'FIRST', 'EVERY', 'SINCE',
                    'DIVINE', 'LOSS', 'TRUTH', 'SOUL', 'PATH', 'WISDOM']
    
    score = 0
    for word in common_words:
        count = text_upper.count(word)
        score += count * len(word)
    
    # Also check for English bigrams
    bigrams = ['TH', 'HE', 'IN', 'ER', 'AN', 'RE', 'ON', 'AT', 'EN', 'ND',
               'TI', 'ES', 'OR', 'TE', 'OF', 'ED', 'IS', 'IT', 'AL', 'AR',
               'ST', 'TO', 'NT', 'NG', 'SE', 'HA', 'AS', 'OU', 'IO', 'LE']
    for bigram in bigrams:
        count = text_upper.count(bigram)
        score += count
    
    return score

def crack_page(page_num, iterations=10000):
    """
    Attempt to crack a simple-substitution page using hill climbing.
    Start with frequency-based mapping, then swap pairs to improve score.
    """
    import random
    
    page_runes = pages.get(page_num, [])
    if not page_runes:
        print(f"Page {page_num}: No data")
        return None
    
    flat_runes = []
    for word in page_runes:
        for rune in word:
            if rune not in SEPARATORS:
                flat_runes.append(rune)
    
    total_runes = len(flat_runes)
    print(f"\nCracking page {page_num} ({total_runes} runes, {len(page_runes)} words)")
    
    # Initial mapping based on frequency
    freq = get_rune_freq(page_runes)
    
    # Start: frequency-based mapping
    mapping, _ = try_frequency_mapping(page_runes)
    
    # Decode with initial mapping and score
    decoded_lines = apply_mapping(page_runes, mapping)
    decoded_text = ' '.join(decoded_lines)
    best_score = score_english(decoded_text)
    
    print(f"Initial score (frequency mapping): {best_score}")
    print(f"Initial decode (first 200 chars):")
    print(f"  {decoded_text[:200]}")
    
    # Hill climbing: swap pairs of mappings to improve score
    best_mapping = mapping.copy()
    
    for iteration in range(iterations):
        # Pick two random runes and swap their mappings
        runes_in_mapping = list(best_mapping.keys())
        if len(runes_in_mapping) < 2:
            break
        
        r1, r2 = random.sample(runes_in_mapping, 2)
        
        # Swap
        new_mapping = best_mapping.copy()
        new_mapping[r1], new_mapping[r2] = new_mapping[r2], new_mapping[r1]
        
        # Decode and score
        new_decoded = ' '.join(apply_mapping(page_runes, new_mapping))
        new_score = score_english(new_decoded)
        
        # Accept if better
        if new_score > best_score:
            best_score = new_score
            best_mapping = new_mapping
            
            if iteration % 1000 == 0:
                print(f"  Iter {iteration}: score={best_score}")
                print(f"  Sample: {new_decoded[:100]}")
    
    # Final result
    final_decoded = ' '.join(apply_mapping(page_runes, best_mapping))
    print(f"\nFinal score: {best_score}")
    print(f"Mapping:")
    for rune in sorted(best_mapping.keys()):
        print(f"  {rune} → {best_mapping[rune]}")
    print(f"\nDecoded text:")
    print(final_decoded[:500])
    if len(final_decoded) > 500:
        print(f"...({len(final_decoded)} total chars)")
    
    return best_mapping, final_decoded

# Try cracking the most promising pages
# Pages with high chi-squared (non-uniform) and lots of text: 9, 6, 5, 4, 8
print("="*60)
print("ATTEMPTING TO CRACK PAGE 9")
print("="*60)
result9 = crack_page(9, 5000)

print("\n" + "="*60)
print("ATTEMPTING TO CRACK PAGE 4")
print("="*60)
result4 = crack_page(4, 5000)
