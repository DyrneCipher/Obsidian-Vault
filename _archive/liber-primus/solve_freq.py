#!/usr/bin/env python3
"""
Liber Primus Solver v2.1: Hill-climbing substitution cipher solver

Key insight from word-length analysis: pages have word-length distributions
very similar to English (avg ~3.6, good mix of 1-2-3-4-5 letter words).
This means: (a) word boundaries are correctly identified by delimiters,
and (b) simple substitution is plausible.

Strategy:
1. For each page, try frequency-based substitution + hill climbing
2. Also try a KEYED approach: derive mapping from page number or master rune
3. Score with combined trigram + frequency + IC metrics
"""

import re
import math
import random
from collections import Counter

# ============================================================
# Constants
# ============================================================
CICADA_RUNES = list("ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ")
ENGLISH_LETTERS = list("abcdefghijklmnopqrstuvwxyz")
NUM_RUNES = len(CICADA_RUNES)  # 29

RUNE_TO_IDX = {r: i for i, r in enumerate(CICADA_RUNES)}

# Standard English letter frequencies (percentages)
ENGLISH_FREQ_PCT = {
    'e': 12.7, 't': 9.1, 'a': 8.2, 'o': 7.5, 'i': 7.0, 'n': 6.7,
    's': 6.3, 'h': 6.1, 'r': 6.0, 'd': 4.3, 'l': 4.0, 'c': 2.8,
    'u': 2.8, 'm': 2.4, 'w': 2.4, 'f': 2.2, 'g': 2.0, 'y': 2.0,
    'p': 1.9, 'b': 1.5, 'v': 1.0, 'k': 0.8, 'j': 0.15, 'x': 0.15,
    'q': 0.10, 'z': 0.07
}

# English bigram frequencies (per 1000)
ENGLISH_BIGRAM_PCT = {
    'th': 356, 'he': 307, 'in': 243, 'er': 205, 'an': 197,
    'on': 176, 're': 175, 'en': 163, 'nd': 157, 'or': 156,
    'ar': 153, 'al': 149, 'te': 147, 'ti': 145, 'at': 141,
    'st': 139, 'is': 138, 'es': 135, 'it': 133, 'ha': 131,
    'ou': 130, 'se': 129, 'of': 128, 'nt': 127, 'ed': 126,
    'ea': 125, 'le': 124, 'ng': 123, 'hi': 121, 'to': 120,
    'ns': 118, 'as': 117, 'el': 115, 'de': 113, 'si': 112,
    'ne': 111, 'me': 110, 'ra': 107, 'li': 106, 'ss': 105,
    'ic': 104, 'ri': 103, 'om': 102, 'ro': 101, 'll': 100,
    'io': 99, 'rs': 98, 'ch': 97, 'la': 96, 'ma': 95, 've': 94,
    'ce': 93, 'ur': 91, 'ca': 90, 'ta': 89, 'il': 88,
}

def score_text(text):
    """Combined scoring function."""
    text_lower = text.lower()
    letters = re.sub(r'[^a-z]', '', text_lower)
    if len(letters) < 20:
        return -9999.0
    
    n = len(letters)
    
    # 1. Index of coherence (IC)
    letter_counts = Counter(letters)
    ic = sum(c * (c - 1) for c in letter_counts.values()) / (n * (n - 1)) if n > 1 else 0
    ic_score = -abs(ic - 0.0667) * 50000  # Penalize deviation from English IC
    
    # 2. Letter frequency chi-squared
    freq_chi = 0.0
    for letter, expected_pct in ENGLISH_FREQ_PCT.items():
        observed = letter_counts.get(letter, 0)
        expected = n * expected_pct / 100
        if expected > 0:
            freq_chi += (observed - expected) ** 2 / expected
    
    # 3. Bigram chi-squared
    bigram_counts = Counter()
    for i in range(n - 1):
        bigram_counts[letters[i:i+2]] += 1
    
    total_ref_bg = sum(ENGLISH_BIGRAM_PCT.values())
    bigram_chi = 0.0
    for bg, expected_pct in ENGLISH_BIGRAM_PCT.items():
        observed = bigram_counts.get(bg, 0)
        expected = (n - 1) * expected_pct / total_ref_bg
        if expected > 0:
            bigram_chi += (observed - expected) ** 2 / expected
    
    # Combined (negative = better)
    return -(freq_chi + bigram_chi * 0.1) + ic_score


# ============================================================
# Parse the transcription file into pages
# ============================================================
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
    """Extract rune word tokens from text."""
    delimiters = set('-./&$§% \n')
    words = []
    current = []
    for ch in text:
        if ch in RUNE_TO_IDX:
            current.append(ch)
        elif current and ch in delimiters:
            words.append(tuple(current))
            current = []
    if current:
        words.append(tuple(current))
    return words


# ============================================================
# Strategy 1: Simple shift cipher (already tried but just to confirm)
# ============================================================
def solve_shift(runes):
    best_score = -999999
    best_shift = 0
    best_text = ""
    for shift in range(26):
        decoded = []
        for r in runes:
            if r in RUNE_TO_IDX:
                decoded.append(ENGLISH_LETTERS[(RUNE_TO_IDX[r] + shift) % 26])
        decoded_str = ''.join(decoded)
        s = score_text(decoded_str)
        if s > best_score:
            best_score = s
            best_shift = shift
            best_text = decoded_str
    return best_shift, best_text, best_score


# ============================================================
# Strategy 2: Keyed shift (each page has its own key rune)
# For key rune at position K: map rune[i] -> letter[(i+K) % 26]
# Already tried — this is same as Strategy 1.
# ============================================================

# ============================================================
# Strategy 3: Affine cipher mod 26
# letter = (a * rune_idx + b) % 26, where gcd(a, 26) = 1
# ============================================================
def solve_affine(runes):
    affine_keys = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]  # coprime with 26
    best_score = -999999
    best_a, best_b = 1, 0
    best_text = ""
    
    for a in affine_keys:
        for b in range(26):
            decoded = []
            for r in runes:
                if r in RUNE_TO_IDX:
                    letter_idx = (a * RUNE_TO_IDX[r] + b) % 26
                    decoded.append(ENGLISH_LETTERS[letter_idx])
            decoded_str = ''.join(decoded)
            s = score_text(decoded_str)
            if s > best_score:
                best_score = s
                best_a, best_b = a, b
                best_text = decoded_str
    
    return best_a, best_b, best_text, best_score


# ============================================================
# Strategy 4: Hill climbing substitution with frequency-based init
# ============================================================
def solve_hill_climb(runes, n_iterations=10000):
    if len(runes) < 20:
        return {}, "", -9999
    
    # Get unique runes and their frequencies
    rune_counts = Counter(runes)
    sorted_runes = [r for r, _ in rune_counts.most_common()]
    
    # We need exactly 26 runes mapped to 26 letters
    # If fewer than 26 distinct runes, pad with unused runes
    used_runes = set(sorted_runes)
    for r in CICADA_RUNES:
        if r not in used_runes:
            sorted_runes.append(r)
    
    # Initial mapping: frequency-based
    freq_order = "etaoinsrhldcumwfgypbvkjxqz"
    
    # Build initial mapping for ALL 29 runes
    current_mapping = {}
    for i in range(min(26, len(sorted_runes))):
        current_mapping[sorted_runes[i]] = freq_order[i]
    # Extra 3 runes: assign remaining least-frequent letters
    remaining = [c for c in ENGLISH_LETTERS if c not in freq_order[:len(sorted_runes[:26])]]
    for i, r in enumerate(sorted_runes[26:]):
        current_mapping[r] = remaining[i] if i < len(remaining) else 'z'
    
    def decode(mapping):
        return ''.join(mapping.get(r, '') for r in runes)
    
    current_text = decode(current_mapping)
    current_score = score_text(current_text)
    
    best_mapping = dict(current_mapping)
    best_score = current_score
    best_text = current_text
    
    # Precompute rune words for speed
    rune_list = list(runes)
    
    for iteration in range(n_iterations):
        # Swap two random mapped runes
        mapped_runes = [r for r in sorted_runes[:26] if r in current_mapping]
        if len(mapped_runes) < 2:
            break
        
        r1, r2 = random.sample(mapped_runes, 2)
        new_mapping = dict(current_mapping)
        new_mapping[r1], new_mapping[r2] = new_mapping[r2], new_mapping[r1]
        
        new_text = ''.join(new_mapping.get(r, '') for r in rune_list)
        new_score = score_text(new_text)
        
        if new_score > current_score:
            current_mapping = new_mapping
            current_score = new_score
            current_text = new_text
            
            if new_score > best_score:
                best_score = new_score
                best_mapping = dict(new_mapping)
                best_text = new_text
    
    return best_mapping, best_text, best_score


def main():
    filepath = '/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt'
    pages = parse_pages(filepath)
    
    print(f"Total pages: {len(pages)}")
    print(f"Rune alphabet ({NUM_RUNES}): {''.join(CICADA_RUNES)}")
    print("=" * 100)
    
    # ============================================================
    # Run all strategies on each page
    # ============================================================
    all_results = []
    
    for page_idx in range(len(pages)):
        runes = extract_runes(pages[page_idx])
        n = len(runes)
        
        if n < 20:
            all_results.append({'page': page_idx, 'len': n, 'best_score': -9999,
                              'best_text': '', 'method': 'none'})
            continue
        
        # Shift
        shift, shift_text, shift_score = solve_shift(runes)
        
        # Affine
        a, b, affine_text, affine_score = solve_affine(runes)
        
        # Hill climbing (shorter iteration count for speed)
        mapping, hc_text, hc_score = solve_hill_climb(runes, n_iterations=2000)
        
        # Pick best
        candidates = [
            ('shift', shift_text, shift_score, f'shift={shift}'),
            ('affine', affine_text, affine_score, f'a={a},b={b}'),
            ('hillclimb', hc_text, hc_score, 'hc'),
        ]
        
        best_method, best_text, best_score, best_extra = max(candidates, key=lambda x: x[2])
        
        all_results.append({
            'page': page_idx,
            'len': n,
            'best_score': best_score,
            'best_text': best_text,
            'method': best_method,
            'extra': best_extra,
        })
        
        # Show results for all pages
        print(f"Page {page_idx:>2} [{best_method:>8}] score={best_score:>10.0f} | {best_text[:70]}")
    
    # Sort by score
    sorted_results = sorted(all_results, key=lambda r: r['best_score'], reverse=True)
    
    print("\n" + "=" * 100)
    print("TOP 20 PAGES BY BEST SCORE:")
    print("=" * 100)
    for r in sorted_results[:20]:
        print(f"  Page {r['page']:>2} | {r['method']:>8} | score={r['best_score']:>10.1f} | len={r['len']:>3} | {r['best_text'][:70]}")
    
    # Write to file
    output_path = '/opt/data/Documents/Obsidian Vault/_agent/workings/liber-primus/solve_v2_results.txt'
    with open(output_path, 'w', encoding='utf-8') as out:
        out.write("LIBER PRIMUS SOLVER V2 RESULTS\n")
        out.write("=" * 100 + "\n\n")
        
        out.write("PAGES SORTED BY BEST SCORE:\n")
        for r in sorted_results:
            out.write(f"\nPage {r['page']} method={r['method']} score={r['best_score']:.0f} len={r['len']}\n")
            out.write(f"  Decoded: {r['best_text'][:200]}\n")
            if r['extra']:
                out.write(f"  Info: {r['extra']}\n")
        out.write("\n\n")
        
        # Per-page analysis
        out.write("DETAILED RESULTS PER PAGE:\n")
        for page_idx in sorted(range(len(all_results)), key=lambda i: i):
            r = all_results[page_idx]
            out.write(f"\n{'='*80}\n")
            out.write(f"Page {r['page']} | len={r['len']} | method={r['method']} | score={r['best_score']:.0f}\n")
            out.write(f"Decoded: {r['best_text']}\n")
    
    print(f"\nResults written to: {output_path}")

if __name__ == '__main__':
    random.seed(42)
    main()
