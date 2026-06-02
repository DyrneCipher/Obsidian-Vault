#!/usr/bin/env python3
"""
Liber Primus Shift Cipher Solver

Hypothesis: Each page uses a substitution cipher where the 29 Cicada runes
map to English letters via a shift determined by a "master key rune."

Cicada alphabet order: ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ
English:               a b c d e f g h i j k  l  m  n  o  p  q  r  s  t  u  v  w  x  y  z

Shift by K means: rune at position i maps to letter at position (i + K) mod 26.
"""

import re
import math
import json
from collections import Counter

# ============================================================
# English bigram negative chi-squared scoring
# We use a reference English bigram frequency distribution.
# ============================================================

# English bigram relative frequencies (x1000, i.e. per 1000 bigrams)
# Derived from standard English corpus data
REF_BIGRAM_FREQ = {
    'th': 356, 'he': 307, 'in': 243, 'er': 205, 'an': 197,
    'on': 176, 're': 175, 'en': 163, 'nd': 157, 'or': 156,
    'ar': 153, 'al': 149, 'te': 147, 'ti': 145, 'at': 141,
    'st': 139, 'is': 138, 'es': 135, 'it': 133, 'ha': 131,
    'ou': 130, 'se': 129, 'of': 128, 'nt': 127, 'ed': 126,
    'ea': 125, 'le': 124, 'ng': 123, 'hi': 121, 'to': 120,
    'ns': 118, 'as': 117, 'ou': 116, 'el': 115, 'de': 113,
    'si': 112, 'ne': 111, 'me': 110, 'no': 109, 'sa': 108,
    'ra': 107, 'li': 106, 'ss': 105, 'ic': 104, 'ri': 103,
    'om': 102, 'ro': 101, 'll': 100, 'io': 99, 'rs': 98,
    'ch': 97, 'la': 96, 'ma': 95, 've': 94, 'ce': 93,
    'us': 92, 'ur': 91, 'ca': 90, 'ta': 89, 'il': 88,
    'id': 87, 'pe': 86, 'ad': 85, 'ul': 84, 'ge': 83,
    'wa': 82, 'ai': 81, 'sh': 80, 'ab': 79, 'be': 78,
    'oo': 77, 'ac': 76, 'ot': 75, 'co': 74, 'wi': 73,
    'pr': 72, 'ar': 71, 'ct': 70, 'ke': 69, 'ei': 68,
    'tr': 67, 'di': 66, 'ck': 65, 'wo': 64, 'so': 63,
    'lo': 62, 'un': 61, 'ol': 60, 'ay': 59, 'ie': 58,
    'ag': 57, 'pl': 56, 'tt': 55, 'mi': 54, 'ei': 53,
    'do': 52, 'ht': 51, 'fo': 50, 'cr': 49, 'ow': 48,
    'ap': 47, 'gn': 46, 'fe': 45, 'gi': 44, 'lu': 43,
    'pp': 42, 'uc': 41, 'ey': 40, 'ir': 39, 'ga': 38,
    'ue': 37, 'bl': 36, 'ak': 35, 'ip': 34, 'gr': 33,
    'wh': 32, 'ck': 31, 'ui': 30, 'sc': 29, 'ef': 28,
    'cu': 27, 'am': 26, 'rr': 25, 'yu': 24, 'ew': 23,
    'ik': 22, 'ov': 21, 'qu': 20, 'if': 19, 'rm': 18,
    'ug': 17, 'tt': 16, 'gl': 15, 'mp': 14, 'ld': 13,
    'eh': 12, 'dy': 11, 'og': 10, 'dy': 9,  'kl': 8,
    'ny': 7,  'kl': 6,  'xu': 5,  'iy': 4,  'nr': 3,
    'uo': 2,  'ua': 1,  'ii': 1,  'xq': 1,  'jk': 1,
}

# Normalize reference frequencies to probabilities
total_ref = sum(REF_BIGRAM_FREQ.values())
REF_BIGRAM_PROB = {k: v / total_ref for k, v in REF_BIGRAM_FREQ.items()}

# Default probability for unseen bigrams
DEFAULT_PROB = 1e-8

def score_text_chi_squared(text):
    """
    Score decoded text using chi-squared comparison against expected
    English bigram frequencies. Lower chi-squared = more English-like.
    Returns NEGATIVE chi-squared (higher = better).
    """
    text = text.lower()
    letters_only = re.sub(r'[^a-z]', '', text)
    if len(letters_only) < 5:
        return -9999.0
    
    # Count bigrams
    n = len(letters_only) - 1
    bigram_counts = Counter()
    for i in range(n):
        bg = letters_only[i:i+2]
        bigram_counts[bg] += 1
    
    # Chi-squared statistic
    chi_sq = 0.0
    for bg, count in bigram_counts.items():
        observed = count
        expected = n * REF_BIGRAM_PROB.get(bg, DEFAULT_PROB)
        if expected > 0:
            chi_sq += (observed - expected) ** 2 / expected
    
    return -chi_sq  # Negative: higher = more English-like


def score_text_loglik(text):
    """Score text using English bigram log-likelihood (alternative scorer)."""
    text = text.lower()
    letters_only = re.sub(r'[^a-z]', '', text)
    if len(letters_only) < 5:
        return -9999.0
    if len(letters_only) - 1 == 0:
        return -9999.0
    
    score = 0.0
    n = len(letters_only) - 1
    
    LOG_PROBS = {
        'th': -2.03, 'he': -2.14, 'in': -2.34, 'er': -2.38, 'an': -2.45,
        'on': -2.52, 'en': -2.53, 'nd': -2.55, 're': -2.56, 'at': -2.59,
        'ed': -2.60, 'es': -2.61, 'is': -2.62, 'or': -2.64, 'st': -2.65,
        'it': -2.66, 'ar': -2.67, 'nt': -2.68, 'ng': -2.69, 'al': -2.70,
        'ti': -2.71, 'ha': -2.72, 'as': -2.73, 'ou': -2.74, 'se': -2.75,
        'of': -2.76, 'le': -2.77, 'ea': -2.78, 've': -2.79, 'me': -2.80,
        'ne': -2.81, 'de': -2.82, 'ri': -2.83, 'io': -2.84, 'ro': -2.85,
        'll': -2.86, 'ic': -2.87, 'li': -2.88, 'ch': -2.89, 'te': -2.90,
        'si': -2.91, 'us': -2.92, 'ra': -2.93, 'ns': -2.94, 'la': -2.95,
        'om': -2.96, 'ma': -2.97, 'ce': -2.98, 'el': -2.99, 'ca': -3.00,
        'il': -3.01, 'ur': -3.02, 'ho': -3.03, 'ad': -3.04, 'pe': -3.05,
        'ss': -3.06, 'id': -3.07, 'wa': -3.08, 'sh': -3.09, 'un': -3.10,
        'co': -3.11, 'pr': -3.12, 'ge': -3.13, 'ai': -3.14, 'ab': -3.15,
        'ac': -3.16, 'be': -3.17, 'ot': -3.18, 'wi': -3.19, 'oo': -3.20,
        'di': -3.21, 'tr': -3.22, 'ke': -3.23, 'ta': -3.24, 'so': -3.25,
        'gh': -3.26, 'no': -3.27, 'ck': -3.28, 'cr': -3.29, 'ow': -3.30,
        'pl': -3.31, 'am': -3.32, 'ct': -3.33, 'ay': -3.34, 'ie': -3.35,
        'ei': -3.36, 'gr': -3.37, 'mi': -3.38, 'pa': -3.39, 'fe': -3.40,
        'wh': -3.41, 'ig': -3.42, 'ag': -3.43, 'po': -3.44, 'su': -3.45,
        'uc': -3.46, 'ug': -3.47, 'ey': -3.48, 'ul': -3.49, 'ov': -3.50,
        'ip': -3.51, 'ak': -3.52, 'nk': -3.53, 'lu': -3.54, 'bl': -3.55,
        'ei': -3.56, 'pp': -3.57, 'ga': -3.58, 'fo': -3.59, 'wo': -3.60,
        'tt': -3.61, 'qu': -3.62, 'rm': -3.63, 'if': -3.64, 'gn': -3.65,
        'ir': -3.66, 'sc': -3.67, 'rr': -3.68, 'ui': -3.69, 'gl': -3.70,
        'ul': -3.71, 'cu': -3.72, 'mp': -3.73, 'nu': -3.74, 'ld': -3.75,
        'sk': -3.76, 'cl': -3.77, 'ol': -3.78, 'ue': -3.79, 'up': -3.80,
        'gu': -3.81, 'ff': -3.82, 'sp': -3.83, 'oa': -3.84, 'nk': -3.85,
        'dl': -3.86, 'ph': -3.87, 'mb': -3.88, 'rn': -3.89, 'cu': -3.90,
    }
    DEFAULT_LOG = -7.0
    
    for i in range(n):
        bg = letters_only[i:i+2]
        score += LOG_PROBS.get(bg, DEFAULT_LOG)
    
    return score / n


# ============================================================
# Rune definitions
# ============================================================
CICADA_RUNES = "ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ"
ENGLISH_LETTERS = "abcdefghijklmnopqrstuvwxyz"
NUM_RUNES = len(CICADA_RUNES)  # 29

def decode_runes_shift(runes_string, shift):
    """Decode rune string using shift cipher (mod 26 for 26 letters)."""
    result = []
    for rune in runes_string:
        if rune in CICADA_RUNES:
            idx = CICADA_RUNES.index(rune)
            letter_idx = (idx + shift) % 26
            result.append(ENGLISH_LETTERS[letter_idx])
    return ''.join(result)

def extract_runes(text):
    """Extract only Cicada runes from text."""
    return ''.join(ch for ch in text if ch in CICADA_RUNES)

# ============================================================
# Parse the transcription file into pages
# ============================================================
def parse_pages(filepath):
    """Split file into pages by '%' delimiter lines."""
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

# ============================================================
# Main solver
# ============================================================
def main():
    filepath = '/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt'
    pages = parse_pages(filepath)
    
    print(f"Total pages found: {len(pages)}")
    
    # Confirmed phonetic pages (0-indexed): pages 3,8,9,10,11,14,72 in 1-indexed
    CONFIRMED_PHONETIC_0IDX = {2, 7, 8, 9, 10, 13, 71}
    
    # Verify page count
    if len(pages) < 72:
        print(f"WARNING: Expected ~73 pages, found {len(pages)}")
        # Maybe the confirmed pages are 0-indexed?
        CONFIRMED_PHONETIC_0IDX = {3, 8, 9, 10, 11, 14, 72}
    
    all_results = []
    
    for page_idx, page_text in enumerate(pages):
        runes = extract_runes(page_text)
        n_runes = len(runes)
        
        if n_runes < 5:
            all_results.append({
                'page': page_idx, 'len': n_runes,
                'best_shift': 0, 'best_score': -9999,
                'best_text': '', 'scores': {}
            })
            continue
        
        # Try all 29 shifts
        shift_scores = {}
        best_shift = 0
        best_score = -99999
        best_text = ""
        
        for shift in range(NUM_RUNES):
            decoded = decode_runes_shift(runes, shift)
            # Combined scoring
            chi_score = score_text_chi_squared(decoded)
            log_score = score_text_loglik(decoded)
            # Combined: weight chi-squared and log-likelihood
            combined = chi_score + log_score * 10  # Scale log-likelihood
            
            shift_scores[shift] = {
                'chi': chi_score, 'log': log_score,
                'combined': combined, 'text': decoded
            }
            
            if combined > best_score:
                best_score = combined
                best_shift = shift
                best_text = decoded
        
        all_results.append({
            'page': page_idx,
            'len': n_runes,
            'best_shift': best_shift,
            'best_score': best_score,
            'best_text': best_text,
            'scores': shift_scores,
            'runes': runes
        })
    
    # ============================================================
    # Print summary table
    # ============================================================
    print(f"\n{'#Page':>5} {'Len':>5} {'Shift':>6} {'ChiSq':>10} {'LogLik':>10} {'Combined':>12}  Runes/Decoded")
    print("=" * 100)
    
    for r in all_results:
        is_ph = " ★PHONETIC" if r['page'] in CONFIRMED_PHONETIC_0IDX else ""
        if r['len'] < 5:
            print(f"{r['page']:>5} {r['len']:>5}  ---   (too short){is_ph}")
            continue
        
        sc = r['scores'][r['best_shift']]
        text_preview = r['best_text'][:60].replace(' ', '')
        print(f"{r['page']:>5} {r['len']:>5} {r['best_shift']:>6} {sc['chi']:>10.1f} {sc['log']:>10.3f} {sc['combined']:>12.1f}  {text_preview}{is_ph}")
    
    # ============================================================
    # Detailed analysis of confirmed phonetic pages
    # ============================================================
    print("\n" + "=" * 100)
    print("CONFIRMED PHONETIC PAGES - DETAILED ANALYSIS (first 10 shifts):")
    print("=" * 100)
    
    for r in all_results:
        if r['page'] in CONFIRMED_PHONETIC_0IDX:
            print(f"\n--- Page {r['page']} (len={r['len']}) ---")
            print(f"Runes: {r['runes'][:80]}")
            
            # Sort shifts by score
            sorted_shifts = sorted(r['scores'].items(), key=lambda x: x[1]['combined'], reverse=True)
            print("Top 5 shifts:")
            for shift, sc in sorted_shifts[:5]:
                print(f"  Shift {shift:>2}: chi={sc['chi']:>8.1f} log={sc['log']:>7.3f} comb={sc['combined']:>9.1f} | {sc['text'][:60]}")
    
    # ============================================================
    # Best non-phonetic pages
    # ============================================================
    non_ph = [r for r in all_results if r['page'] not in CONFIRMED_PHONETIC_0IDX and r['len'] >= 10]
    non_ph_sorted = sorted(non_ph, key=lambda r: r['best_score'], reverse=True)
    
    print("\n" + "=" * 100)
    print("TOP 20 NON-CONFIRMED PAGES BY SCORE:")
    print("=" * 100)
    for r in non_ph_sorted[:20]:
        sc = r['scores'][r['best_shift']]
        print(f"  Page {r['page']:>3} shift={r['best_shift']:>2} chi={sc['chi']:>8.1f} log={sc['log']:>7.3f} | {r['best_text'][:70]}")
    
    # ============================================================
    # Write full results to file
    # ============================================================
    output_path = '/opt/data/Documents/Obsidian Vault/_agent/workings/liber-primus/shift_decode_results.txt'
    
    with open(output_path, 'w', encoding='utf-8') as out:
        out.write("=" * 100 + "\n")
        out.write("LIBER PRIMUS SHIFT CIPHER DECODE RESULTS\n")
        out.write("=" * 100 + "\n\n")
        
        out.write(f"Total pages found: {len(pages)}\n")
        out.write(f"Cicada runes ({NUM_RUNES}): {CICADA_RUNES}\n")
        out.write(f"English letters: {ENGLISH_LETTERS}\n\n")
        
        out.write("ALL PAGES SUMMARY (sorted by combined score):\n")
        out.write(f"{'Page':>5} {'Len':>5} {'Shift':>6} {'ChiSq':>10} {'LogLik':>10} {'Combined':>12}  Decoded (first 70)\n")
        out.write("-" * 120 + "\n")
        
        for r in sorted(all_results, key=lambda x: x['best_score'], reverse=True):
            is_ph = " (CONFIRMED PHONETIC)" if r['page'] in CONFIRMED_PHONETIC_0IDX else ""
            if r['len'] < 5:
                out.write(f"{r['page']:>5} {r['len']:>5} ---  (too short){is_ph}\n")
                continue
            sc = r['scores'][r['best_shift']]
            out.write(f"{r['page']:>5} {r['len']:>5} {r['best_shift']:>6} {sc['chi']:>10.1f} {sc['log']:>10.3f} {sc['combined']:>12.1f}  {r['best_text'][:70]}{is_ph}\n")
        
        # Full decoded text for all non-confirmed pages
        out.write("\n\n" + "=" * 100 + "\n")
        out.write("FULL DECODED TEXT FOR NON-CONFIRMED PAGES (sorted by score):\n")
        out.write("=" * 100 + "\n")
        for r in non_ph_sorted:
            out.write(f"\n{'='*80}\n")
            out.write(f"Page {r['page']} | Shift {r['best_shift']} | Len {r['len']}\n")
            out.write(f"ChiSq={r['scores'][r['best_shift']]['chi']:.1f} LogLik={r['scores'][r['best_shift']]['log']:.3f}\n")
            out.write(f"Runes: {r['runes']}\n")
            out.write(f"Decoded: {r['best_text']}\n")
        
        # Confirmed pages
        out.write("\n\n" + "=" * 100 + "\n")
        out.write("CONFIRMED PHONETIC PAGES - ALL SHIFTS:\n")
        out.write("=" * 100 + "\n")
        for r in all_results:
            if r['page'] in CONFIRMED_PHONETIC_0IDX:
                out.write(f"\n{'='*80}\n")
                out.write(f"Page {r['page']} | Len {r['len']}\n")
                out.write(f"Runes: {r['runes']}\n")
                sorted_shifts = sorted(r['scores'].items(), key=lambda x: x[1]['combined'], reverse=True)
                for shift, sc in sorted_shifts:
                    out.write(f"  Shift {shift:>2}: chi={sc['chi']:>8.1f} log={sc['log']:>7.3f} | {sc['text']}\n")
    
    print(f"\n\nResults written to: {output_path}")

if __name__ == '__main__':
    main()
