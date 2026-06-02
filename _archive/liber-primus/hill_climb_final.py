#!/usr/bin/env python3
"""
FINAL APPRACH: Per-page frequency analysis.
For each page, sort runes by frequency, map to English letters by frequency.
Then refine using bigram analysis.
"""
import re, math, random
from collections import Counter

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

def get_flat(pn):
    return [r for w in PAGES.get(pn, []) for r in w]

ENG_FREQ_ORDER = 'etaoinshrdlcumwfgypbvkjxq .,'
# 29 characters: 26 letters + space + comma + period

def decode_page(page_num):
    """Decode a page using frequency-based mapping + hill climbing"""
    runes = get_flat(page_num)
    n = len(runes)
    if n < 20:
        return None
    
    # Initial mapping: sort runes by frequency, map to English by frequency
    rf = Counter(runes)
    runes_by_freq = [r for r, _ in rf.most_common()]
    
    # Add any missing runes
    for r in RUNES:
        if r not in runes_by_freq:
            runes_by_freq.append(r)
    
    mapping = {}
    for i, r in enumerate(runes_by_freq):
        if i < len(ENG_FREQ_ORDER):
            mapping[r] = ENG_FREQ_ORDER[i]
    
    # Ensure ALL runes have a mapping
    for r in RUNES:
        if r not in mapping:
            mapping[r] = '?'
    
    def apply(mapping):
        return ''.join(mapping.get(r, '?') for r in runes)
    
    def score(text):
        """Score using letter frequencies + common words"""
        # Letter freq score
        lc = Counter(c for c in text.lower() if c.isalpha())
        total = sum(lc.values())
        if total == 0:
            return -999999
        
        eng_freq = {
            'e': 0.127, 't': 0.091, 'a': 0.082, 'o': 0.075, 'i': 0.070,
            'n': 0.067, 's': 0.063, 'h': 0.061, 'r': 0.060, 'd': 0.043,
            'l': 0.040, 'c': 0.028, 'u': 0.028, 'm': 0.024, 'w': 0.024,
            'f': 0.022, 'g': 0.020, 'y': 0.020, 'p': 0.019, 'b': 0.015,
            'v': 0.010, 'k': 0.008, 'j': 0.002, 'x': 0.002, 'q': 0.001, 'z': 0.001,
        }
        
        chi_sq = 0
        for letter, expected in eng_freq.items():
            observed = lc.get(letter, 0) / total
            if expected > 0:
                chi_sq += (observed - expected) ** 2 / expected
        
        # Word bonus
        text_lower = text.lower()
        word_bonus = 0
        common = ['the','and','of','to','in','is','it','for','that','was','on','are',
                  'be','have','with','will','not','this','but','they','from','or','an',
                  'at','as','were','which','their','one','all','been','can','who','if',
                  'may','so','no','we','he','she','you','my','me','do','go','come','know',
                  'make','like','time','just','take','back','find','first','every','since',
                  'some','what','when','man','many','each','way','day','divine','truth',
                  'wisdom','soul','death','loss','things','most','nothing','enough','strong',
                  'weak','follow','belong','reason','instruction','question','discover',
                  'impose','within','program','mind','reality','parable','instar','emerge',
                  'shed','circumference','consumption','preservation','adherence','deception',
                  'sacred','totient','function','encrypted','primes','enlightened','illusion',
                  'journey','struggle','suffering','pilgrimage','cabal','shadows','aethereal',
                  'buffers','carnal','obscura','mobius','analog','mournful','void','wiped',
                  'imagination','desire','appetite','ruling','faculty']
        for w in common:
            count = text_lower.count(w)
            word_bonus += count * len(w)
        
        return -chi_sq * 1000 + word_bonus * 5
    
    # Hill climbing
    current_mapping = dict(mapping)
    current_text = apply(current_mapping)
    current_score = score(current_text)
    
    best_mapping = dict(current_mapping)
    best_score = current_score
    best_text = current_text
    
    temperature = 1.0
    cooling = 0.9999
    
    for iteration in range(500000):
        # Swap two random runes
        r1, r2 = random.sample(RUNES, 2)
        new_mapping = dict(current_mapping)
        new_mapping[r1], new_mapping[r2] = new_mapping[r2], new_mapping[r1]
        
        new_text = apply(new_mapping)
        new_score = score(new_text)
        
        # Accept or reject
        delta = new_score - current_score
        if delta > 0 or random.random() < math.exp(delta / temperature):
            current_mapping = new_mapping
            current_score = new_score
            current_text = new_text
            
            if current_score > best_score:
                best_score = current_score
                best_mapping = dict(current_mapping)
                best_text = current_text
        
        temperature *= cooling
        
        if iteration % 100000 == 0 and iteration > 0:
            print(f"  Page {page_num}, iter {iteration}: best={best_score:.1f}, current={current_score:.1f}")
    
    return best_score, best_text, best_mapping

# Decode all unsolved pages
SOLVED = {3, 8, 9, 10, 11, 14, 72}

print("=" * 70)
print("Per-page frequency analysis with hill climbing (500K iterations)")
print("=" * 70)

all_results = {}
for pn in sorted(PAGES.keys()):
    if pn in SOLVED:
        continue
    runes = get_flat(pn)
    if len(runes) < 30:
        continue
    
    print(f"\nDecoding page {pn} ({len(runes)} runes)...")
    result = decode_page(pn)
    if result:
        sc, text, mapping = result
        all_results[pn] = (sc, text)
        marker = " ***" if sc > 50 else ""
        print(f"  Score: {sc:.1f}{marker}")
        print(f"  Text: {text[:100]}")

print("\n\nBest results:")
sorted_r = sorted(all_results.items(), key=lambda x: -x[1][0])
for pn, (sc, text) in sorted_r[:20]:
    print(f"Page {pn:2d}: score={sc:8.1f}")
    print(f"  {text[:100]}")
