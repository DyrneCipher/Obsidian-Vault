#!/usr/bin/env python3
"""
Pure substitution cipher solver for Liber Primus.
Treats each rune as mapping to a specific English letter.
Uses simulated annealing / hill climbing with proper English frequency scoring.

Key advantage of being AI: can try MILLIONS of mappings per second
and evaluate English-ness using proper n-gram statistics.
"""
import re, random, math
from collections import Counter

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

def get_flat_runes(pn):
    return [r for w in PAGES.get(pn, []) for r in w]

# English letter frequencies
ENGLISH_FREQ = {
    'a': 0.08167, 'b': 0.01492, 'c': 0.02782, 'd': 0.04253, 'e': 0.12702,
    'f': 0.02228, 'g': 0.02015, 'h': 0.06094, 'i': 0.06966, 'j': 0.00153,
    'k': 0.00772, 'l': 0.04025, 'm': 0.02406, 'n': 0.06749, 'o': 0.07507,
    'p': 0.01929, 'q': 0.00095, 'r': 0.05987, 's': 0.06327, 't': 0.09056,
    'u': 0.02758, 'v': 0.00978, 'w': 0.02360, 'x': 0.00150, 'y': 0.01974,
    'z': 0.00074,
}

# Log-likelihood scoring
def score_eng_ngram(text):
    """Score English using letter + bigrams"""
    text = text.lower().replace(' ', '')
    n = len(text)
    if n == 0:
        return -999999
    
    # Letter freq
    letter_counts = Counter(c for c in text if c.isalpha())
    total = sum(letter_counts.values())
    if total == 0:
        return -999999
    
    score = 0
    for letter, expected in ENGLISH_FREQ.items():
        observed = letter_counts.get(letter, 0) / total
        if observed > 0 and expected > 0:
            score += letter_counts.get(letter, 0) * (math.log(expected) - math.log(observed))
        elif expected > 0:
            # Penalty for missing expected letters
            score -= 0.5
    
    # Bigram scoring
    bigrams = {}
    for i in range(n - 1):
        bg = text[i:i+2]
        if bg.isalpha():
            bigrams[bg] = bigrams.get(bg, 0) + 1
    
    common_bigrams = {
        'th': 0.0356, 'he': 0.0307, 'in': 0.0243, 'er': 0.0205, 'an': 0.0199,
        're': 0.0185, 'on': 0.0176, 'at': 0.0149, 'en': 0.0145, 'nd': 0.0135,
        'ti': 0.0134, 'es': 0.0134, 'or': 0.0128, 'te': 0.0120, 'of': 0.0117,
        'ed': 0.0117, 'is': 0.0113, 'it': 0.0112, 'al': 0.0109, 'ar': 0.0107,
        'st': 0.0105, 'to': 0.0104, 'nt': 0.0104, 'ng': 0.0095, 'se': 0.0093,
        'ha': 0.0093, 'as': 0.0087, 'ou': 0.0087, 'io': 0.0083, 'le': 0.0083,
        've': 0.0083, 'co': 0.0079, 'me': 0.0079, 'de': 0.0076, 'hi': 0.0076,
        'ri': 0.0073, 'ro': 0.0073, 'ic': 0.0070, 'ne': 0.0069, 'ea': 0.0069,
        'ra': 0.0062, 'ce': 0.0065, 'li': 0.0062, 'ch': 0.0060, 'll': 0.0058,
        'be': 0.0058, 'ma': 0.0057, 'si': 0.0055, 'om': 0.0055, 'ur': 0.0054,
    }
    
    bg_total = sum(bigrams.values())
    if bg_total > 0:
        for bg, expected_pct in common_bigrams.items():
            observed_pct = bigrams.get(bg, 0) / bg_total
            if observed_pct > 0:
                score += bigrams.get(bg, 0) * math.log(expected_pct / observed_pct) * 0.5
    
    return score

def apply_mapping(runes, mapping):
    """Apply rune -> letter mapping"""
    return ''.join(mapping.get(r, '?') for r in runes)

def crack_page(page_num, iterations=50000):
    """Hill climbing solver for a single page"""
    runes = get_flat_runes(page_num)
    if len(runes) < 20:
        return None
    
    # Initial mapping: random
    letters = list('abcdefghijklmnopqrstuvwxyz') + [' '] * 3
    random.shuffle(letters)
    mapping = {}
    for i, r in enumerate(RUNES):
        if i < len(letters):
            mapping[r] = letters[i]
    
    # Score initial
    text = apply_mapping(runes, mapping)
    best_score = score_eng_ngram(text)
    best_mapping = dict(mapping)
    
    for _ in range(iterations):
        # Swap two random letters in the mapping
        new_mapping = dict(mapping)
        r1, r2 = random.sample(RUNES, 2)
        new_mapping[r1], new_mapping[r2] = new_mapping[r2], new_mapping[r1]
        
        # Score
        new_text = apply_mapping(runes, new_mapping)
        new_score = score_eng_ngram(new_text)
        
        # Accept if better
        if new_score > best_score:
            best_score = new_score
            best_mapping = dict(new_mapping)
            mapping = new_mapping
    
    return best_score, apply_mapping(runes, best_mapping), best_mapping

# Try cracking the pages that don't work with phonetic reading
PAGE_SOLVED = {3, 8, 9, 10, 11, 14, 72}
TARGET_PAGES = [pn for pn in sorted(PAGES.keys()) if pn not in PAGE_SOLVED and len(get_flat_runes(pn)) >= 50]

print("Pure substitution cipher cracking (hill climbing)")
print("="*70)

all_results = {}
for pn in TARGET_PAGES[:20]:  # First 20 unsolved pages
    result = crack_page(pn, iterations=100000)
    if result:
        score, text, mapping = result
        n = len(get_flat_runes(pn))
        all_results[pn] = (score, text, n)
        print("Page %2d: score=%8.1f (%4d runes)" % (pn, score, n))
        print("  " + text[:100])

# Show best results
print("\n\nBest results:")
sorted_r = sorted(all_results.items(), key=lambda x: -x[1][0])
for pn, (score, text, n) in sorted_r[:10]:
    print("Page %2d: score=%8.1f (%d runes)" % (pn, score, n))
    print("  " + text[:100])
