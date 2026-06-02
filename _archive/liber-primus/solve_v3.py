#!/usr/bin/env python3
"""
Liber Primus Solver v3: Deep dive on promising pages

Page 9 shows fragments of real English: "te ware t ware not..."
This is very close. Let's run extensive hill climbing on the best pages
and try to find the complete mapping.

Also: let's check if the cipher uses a DIFFERENT rune ordering than the
standard Cicada order. Maybe the key is the ordering itself.
"""

import re
import math
import random
import itertools
from collections import Counter

# ============================================================
# Constants
# ============================================================
CICADA_RUNES = list("ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ")
ENGLISH_LETTERS = list("abcdefghijklmnopqrstuvwxyz")
NUM_RUNES = len(CICADA_RUNES)  # 29

RUNE_TO_IDX = {r: i for i, r in enumerate(CICADA_RUNES)}

# English letter frequencies (percentages)
ENGLISH_FREQ_PCT = {
    'e': 12.7, 't': 9.1, 'a': 8.2, 'o': 7.5, 'i': 7.0, 'n': 6.7,
    's': 6.3, 'h': 6.1, 'r': 6.0, 'd': 4.3, 'l': 4.0, 'c': 2.8,
    'u': 2.8, 'm': 2.4, 'w': 2.4, 'f': 2.2, 'g': 2.0, 'y': 2.0,
    'p': 1.9, 'b': 1.5, 'v': 1.0, 'k': 0.8, 'j': 0.15, 'x': 0.15,
    'q': 0.10, 'z': 0.07
}

# Common English words for validation
COMMON_WORDS = {
    'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'her',
    'was', 'one', 'our', 'out', 'his', 'has', 'had', 'how', 'its', 'may',
    'new', 'now', 'old', 'see', 'way', 'who', 'did', 'get', 'let', 'say',
    'she', 'too', 'use', 'what', 'will', 'this', 'that', 'with', 'have',
    'from', 'they', 'been', 'were', 'said', 'each', 'make', 'like', 'into',
    'time', 'very', 'when', 'come', 'made', 'find', 'more', 'long', 'look',
    'than', 'first', 'word', 'down', 'side', 'been', 'call', 'who', 'oil',
    'sit', 'now', 'find', 'any', 'day', 'get', 'has', 'him', 'how', 'its',
    'may', 'new', 'old', 'see', 'way', 'did', 'let', 'put', 'say', 'she',
    'too', 'use', 'which', 'would', 'their', 'there', 'these', 'those',
    'being', 'doing', 'having', 'should', 'could', 'about', 'after', 'again',
    'begin', 'before', 'between', 'through', 'because', 'without', 'nothing',
    'something', 'everything', 'beautiful', 'understand', 'practice',
}


def score_text_advanced(text):
    """Advanced scoring using multiple metrics."""
    text_lower = text.lower()
    letters = re.sub(r'[^a-z]', '', text_lower)
    if len(letters) < 10:
        return -9999.0
    
    n = len(letters)
    score = 0.0
    
    # 1. Letter frequency
    letter_counts = Counter(letters)
    freq_chi = 0.0
    for letter, expected_pct in ENGLISH_FREQ_PCT.items():
        observed = letter_counts.get(letter, 0)
        expected = n * expected_pct / 100
        if expected > 0:
            freq_chi += (observed - expected) ** 2 / expected
    score -= freq_chi * 0.01
    
    # 2. IC
    ic = sum(c * (c - 1) for c in letter_counts.values()) / (n * (n - 1)) if n > 1 else 0
    score -= abs(ic - 0.0667) * 500
    
    # 3. Common word detection
    word_count = 0
    for length in range(2, 8):
        for i in range(n - length + 1):
            candidate = letters[i:i+length]
            if candidate in COMMON_WORDS:
                word_count += length  # Weight by word length
    score += word_count * 5
    
    # 4. Common bigrams
    common_bigrams = {'th', 'he', 'in', 'er', 'an', 'on', 'en', 'nd', 'or',
                     'ar', 'al', 'te', 'is', 'es', 'it', 'at', 'st', 'to',
                     'nt', 'ng', 'se', 'ha', 'ou', 're', 'ed', 'ea', 'ti'}
    for i in range(n - 1):
        if letters[i:i+2] in common_bigrams:
            score += 1
    
    return score


def parse_pages(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    lines = content.split('\n')
    pages = []
    current_page = []
    for line in lines:
        if line.strip() == '%':
            if current_page:
                pages.append('\n'.join(current_page))
                current_page = []
        else:
            current_page.append(line)
    if current_page:
        pages.append('\n'.join(current_page))
    return pages


def extract_runes(text):
    return ''.join(ch for ch in text if ch in RUNE_TO_IDX)


def extract_rune_words(text):
    delimiters = set('-./&$§% \n')
    words = []
    current = []
    for ch in text:
        if ch in RUNE_TO_IDX:
            current.append(ch)
        elif current and ch in delimiters:
            words.append(''.join(current))
            current = []
    if current:
        words.append(''.join(current))
    return words


def deep_hill_climb(runes, n_iterations=50000, restarts=10):
    """Extended hill climbing with random restarts."""
    if len(runes) < 10:
        return {}, "", -9999
    
    rune_counts = Counter(runes)
    sorted_runes = [r for r, _ in rune_counts.most_common()]
    used_runes = set(sorted_runes)
    for r in CICADA_RUNES:
        if r not in used_runes:
            sorted_runes.append(r)
    
    freq_order = "etaoinsrhldcumwfgypbvkjxqz"
    rune_list = list(runes)
    
    global_best_score = -9999
    global_best_mapping = {}
    global_best_text = ""
    
    for restart in range(restarts):
        if restart == 0:
            # Frequency-based init
            current_mapping = {}
            for i in range(min(26, len(sorted_runes))):
                current_mapping[sorted_runes[i]] = freq_order[i]
            remaining = [c for c in ENGLISH_LETTERS if c not in freq_order[:len(sorted_runes[:26])]]
            for i, r in enumerate(sorted_runes[26:]):
                current_mapping[r] = remaining[i] if i < len(remaining) else 'z'
        else:
            # Random init
            letters_shuffled = list(ENGLISH_LETTERS)
            random.shuffle(letters_shuffled)
            current_mapping = {}
            for i in range(min(26, len(sorted_runes))):
                current_mapping[sorted_runes[i]] = letters_shuffled[i]
            remaining = [c for c in ENGLISH_LETTERS if c not in letters_shuffled[:len(sorted_runes[:26])]]
            for i, r in enumerate(sorted_runes[26:]):
                current_mapping[r] = remaining[i] if i < len(remaining) else 'z'
        
        current_text = ''.join(current_mapping.get(r, '') for r in rune_list)
        current_score = score_text_advanced(current_text)
        
        prev_score = -9999
        no_improve_count = 0
        
        for iteration in range(n_iterations):
            mapped_runes = [r for r in sorted_runes[:26] if r in current_mapping]
            if len(mapped_runes) < 2:
                break
            
            r1, r2 = random.sample(mapped_runes, 2)
            new_mapping = dict(current_mapping)
            new_mapping[r1], new_mapping[r2] = new_mapping[r2], new_mapping[r1]
            
            new_text = ''.join(new_mapping.get(r, '') for r in rune_list)
            new_score = score_text_advanced(new_text)
            
            if new_score > current_score:
                current_mapping = new_mapping
                current_score = new_score
                current_text = new_text
                no_improve_count = 0
                
                if new_score > global_best_score:
                    global_best_score = new_score
                    global_best_mapping = dict(new_mapping)
                    global_best_text = new_text
            else:
                no_improve_count += 1
            
            # Early stopping if no improvement for many iterations
            if no_improve_count > 5000:
                break
    
    return global_best_mapping, global_best_text, global_best_score


def try_all_rune_orderings_for_page(runes, page_words):
    """
    What if the rune-letter mapping is based on a different ordering?
    Try: sort runes by some property (frequency in page, Unicode point, etc.)
    and map to English frequency order.
    """
    rune_counts = Counter(runes)
    
    # Method 1: Sort by frequency in page
    by_freq = sorted(CICADA_RUNES, key=lambda r: -rune_counts.get(r, 0))
    freq_order = "etaoinsrhldcumwfgypbvkjxqz"
    mapping1 = {}
    for i, r in enumerate(by_freq[:26]):
        mapping1[r] = freq_order[i]
    remaining = [c for c in ENGLISH_LETTERS if c not in freq_order[:26]]
    for i, r in enumerate(by_freq[26:]):
        mapping1[r] = remaining[i] if i < len(remaining) else 'z'
    text1 = ''.join(mapping1.get(r, '') for r in runes)
    score1 = score_text_advanced(text1)
    
    # Method 2: Standard Cicada order (no shift)
    mapping2 = {}
    for i, r in enumerate(CICADA_RUNES[:26]):
        mapping2[r] = freq_order[i]
    remaining2 = [c for c in ENGLISH_LETTERS if c not in freq_order[:26]]
    for i, r in enumerate(CICADA_RUNES[26:]):
        mapping2[r] = remaining2[i] if i < len(remaining2) else 'z'
    text2 = ''.join(mapping2.get(r, '') for r in runes)
    score2 = score_text_advanced(text2)
    
    # Method 3: Unicode code point order
    by_unicode = sorted(CICADA_RUNES)
    mapping3 = {}
    for i, r in enumerate(by_unicode[:26]):
        mapping3[r] = freq_order[i]
    remaining3 = [c for c in ENGLISH_LETTERS if c not in freq_order[:26]]
    for i, r in enumerate(by_unicode[26:]):
        mapping3[r] = remaining3[i] if i < len(remaining3) else 'z'
    text3 = ''.join(mapping3.get(r, '') for r in runes)
    score3 = score_text_advanced(text3)
    
    methods = [
        ('freq_in_page', text1, score1, mapping1),
        ('cicada_order', text2, score2, mapping2),
        ('unicode_order', text3, score3, mapping3),
    ]
    
    return max(methods, key=lambda x: x[2])


def main():
    filepath = '/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt'
    pages = parse_pages(filepath)
    
    print(f"Total pages: {len(pages)}")
    print("=" * 100)
    
    # Focus on pages that looked most promising from v2
    target_pages = [8, 9, 6, 0, 72, 4, 5, 10, 3, 7]
    
    print("\nDEEP HILL CLIMBING (50k iterations, 10 restarts per page):")
    print("=" * 100)
    
    for page_idx in target_pages:
        if page_idx >= len(pages):
            continue
        runes = extract_runes(pages[page_idx])
        words = extract_rune_words(pages[page_idx])
        
        if len(runes) < 20:
            continue
        
        print(f"\n--- Page {page_idx} ({len(runes)} runes, {len(words)} words) ---")
        
        # Quick frequency-order attempts
        best_method_name, best_method_text, best_method_score, best_method_mapping = try_all_rune_orderings_for_page(runes, words)
        print(f"  Best freq-order method: {best_method_name} (score={best_method_score:.0f})")
        print(f"  Text: {best_method_text[:80]}")
        
        # Deep hill climbing
        mapping, text, score = deep_hill_climb(runes, n_iterations=50000, restarts=5)
        print(f"  Best hill-climb score: {score:.0f}")
        print(f"  Text: {text[:100]}")
        
        # Show partial words in decoded text
        words_decoded = []
        for i, rune_word in enumerate(words):
            decoded_word = ''.join(mapping.get(r, '?') for r in rune_word)
            words_decoded.append(decoded_word)
        
        print(f"  Decoded words: {words_decoded[:20]}")
    
    # ============================================================
    # Special investigation: Page 9 looked closest to English
    # "te ware t ware not" -> "we are what we are not"
    # ============================================================
    print("\n" + "=" * 100)
    print("SPECIAL: Page 9 Analysis")
    print("=" * 100)
    
    runes9 = extract_runes(pages[9])
    words9 = extract_rune_words(pages[9])
    
    print(f"Page 9: {len(runes9)} runes, {len(words9)} words")
    print(f"Rune words: {words9[:20]}")
    print(f"All words: {words9}")
    
    # What if the text is "we are what we are not..."?
    # That would mean the first few rune-words map to english words
    print("\n  Rune word lengths:", [len(w) for w in words9[:15]])
    
    # Let's check repeated patterns
    word_counts9 = Counter(words9)
    print(f"  Repeated rune-words: {word_counts9.most_common(10)}")
    
    # The hint from v2 hill climbing: "tewaretwaitewarenotuklrmmangtetdllnoiuehisofenorpwlaiesioouiadntwaiten"
    # Fragments: "te" "ware" "t" "ware" "not" "uklr" "mman" ...
    # If "ware" = "ware", then ᚹᚫᚱᛖ = w,a,r,e
    # That means: ᚹ->w, ᚫ->a, ᚱ->r, ᛖ->e
    
    # Let's check what rune-to-letter v2 found as the best mapping for page 9
    # and see if it's consistent with known phonetic conventions
    
    # First, try the hypothesis: page 9 encodes "we are what we are not"
    # Words: te ware t ware not uklr mman...
    # The partial decoding "tewaretware..." suggests:
    # - 't' rune may map to 't' or 'w' 
    # - 'e' rune may map to 'e' or 'a'
    
    # Let's try: assume the text is "we are what we are not ..."
    # and see if the rune pattern matches
    test_plaintext = "wearewhatarenotbylycanderandwewillnotbestrongenoughtolaterobtainwhatweneedmost"
    
    # Map rune words to expected english words
    # First, let's just look at the pattern of repeated rune words
    # and repeated english words
    
    # Repeated words in English plaintext: "we"(x4), "are"(x2), "what"(x1), "not"(x1)
    # So "we" (2-letter) should appear 4 times
    
    two_letter_words = [(w, c) for w, c in word_counts9.items() if len(w) == 2]
    print(f"\n  Two-letter rune words: {sorted(two_letter_words, key=lambda x: -x[1])}")
    
    # If "we" maps to a common 2-letter rune word...
    # Most common 2-letter rune words should be common English words
    
    # Let's see all words with their rune composition
    print("\n  All rune words in page 9:")
    unique_words = list(dict.fromkeys(words9))  # preserve order
    for w in unique_words[:25]:
        print(f"    {' '.join(w)} -> {w} (len={len(w)})")
    
    # ============================================================
    # Try: master-key approach where the key is a well-known phrase
    # ============================================================
    print("\n" + "=" * 100)
    print("MASTER KEY APPROACH: Try known English rune-to-letter mappings")
    print("=" * 100)
    
    # The confirmed phonetic pages map runes to their Anglo-Saxon sounds.
    # What if the OTHER pages use the SAME mapping, but with a polyalphabetic
    # cipher (Vigenère)?
    
    # Phonetic values for the 29 runes:
    PHONETIC = {
        'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
        'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
        'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
        'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
        'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', 'ᛡ': 'io'
    }
    
    # For page 3 (confirmed), reading phonetically gives the message
    # For other pages, what if we take the phonetic values as a LAYER
    # and then need to decode further?
    
    # Page 9 phonetic reading:
    ph9 = ''.join(PHONETIC.get(r, '') for r in runes9)
    print(f"  Page 9 phonetic reading: {ph9[:100]}")
    
    # Let's also check page 8
    runes8 = extract_runes(pages[8])
    ph8 = ''.join(PHONETIC.get(r, '') for r in runes8)
    print(f"  Page 8 phonetic reading: {ph8[:100]}")
    
    # And page 6 (highest scoring from v2)
    runes6 = extract_runes(pages[6])
    ph6 = ''.join(PHONETIC.get(r, '') for r in runes6)
    print(f"  Page 6 phonetic reading: {ph6[:100]}")
    
    # Page 0
    runes0 = extract_runes(pages[0])
    ph0 = ''.join(PHONETIC.get(r, '') for r in runes0)
    print(f"  Page 0 phonetic reading: {ph0[:100]}")

if __name__ == '__main__':
    random.seed(42)
    main()
