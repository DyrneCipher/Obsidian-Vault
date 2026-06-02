#!/usr/bin/env python3
"""
LIBER PRIMUS — BRUTE FORCE VIGENÈRE CRACKER
Uses AI-scale computational advantages:
1. Try millions of key combinations
2. Sophisticated English scoring using n-gram statistics
3. Exploit known plaintext from decoded pages as cribs

Dyrne, June 2026 — working while Brandon sleeps
"""

import re, math, itertools
from collections import Counter

# ================================================================
# SETUP
# ================================================================

# 29-character Cicada rune alphabet
RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

# Anglo-Saxon phonetic values
PHON = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', 'ᛡ': 'io',
}

# Load master transcription
with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

def get_flat_runes(page_num):
    """Get flat list of runes for a page"""
    result = []
    for word in PAGES.get(page_num, []):
        for rune in word:
            result.append(rune)
    return result

# ================================================================
# ENGLISH SCORING — using log-likelihood of letter trigrams
# This is MUCH better than simple word matching
# ================================================================

# English letter frequencies (log probabilities)
LOG_ENGLISH = {
    'a': -2.3026, 'b': -4.6052, 'c': -3.5066, 'd': -3.2189, 'e': -1.6094,
    'f': -3.9120, 'g': -4.0943, 'h': -3.2189, 'i': -2.5257, 'j': -6.2146,
    'k': -4.7875, 'l': -3.4012, 'm': -3.6889, 'n': -2.7726, 'o': -2.8034,
    'p': -4.2687, 'q': -6.2146, 'r': -2.9957, 's': -2.7726, 't': -1.9459,
    'u': -3.6889, 'v': -4.6052, 'w': -4.0943, 'x': -5.2983, 'y': -4.0943,
    'z': -6.2146,
}

# Common English bigrams (for additional scoring)
COMMON_BIGRAMS = set([
    'th', 'he', 'in', 'er', 'an', 're', 'on', 'at', 'en', 'nd', 'ti', 'es',
    'or', 'te', 'of', 'ed', 'is', 'it', 'al', 'ar', 'st', 'to', 'nt', 'ng',
    'se', 'ha', 'as', 'ou', 'io', 'le', 've', 'co', 'me', 'de', 'hi', 'ri',
    'ro', 'ic', 'ne', 'ea', 'ra', 'ce', 'li', 'ch', 'll', 'be', 'ma', 'si',
    'om', 'ur', 'ca', 'el', 'ta', 'la', 'ns', 'ge', 'ly', 'ei', 'ol', 'ft',
    'oo', 'ee', 'so', 'pe', 'do', 'no', 'ow', 'us', 'op', 'ay', 'ag', 'ab',
    'ac', 'ad', 'af', 'ai', 'ak', 'am', 'ap', 'av', 'aw', 'az',
])

def score_english_advanced(text):
    """Score text using letter frequencies + bigram frequencies + word detection"""
    text_lower = text.lower()
    
    # Letter frequency score
    letter_counts = Counter(c for c in text_lower if c.isalpha())
    total = sum(letter_counts.values())
    if total == 0:
        return -999999
    
    letter_score = 0
    for letter, count in letter_counts.items():
        expected_pct = 10 ** LOG_ENGLISH.get(letter, -6) if letter in LOG_ENGLISH else 0.001
        observed_pct = count / total
        # Log-likelihood
        if observed_pct > 0 and expected_pct > 0:
            letter_score += count * math.log(expected_pct)
    
    # Bigram score
    bigram_score = 0
    for i in range(len(text_lower) - 1):
        bg = text_lower[i:i+2]
        if bg in COMMON_BIGRAMS:
            bigram_score += 2
    
    # Word detection
    word_score = 0
    words = re.findall(r'[a-z]+', text_lower)
    common_words = {'the', 'and', 'of', 'to', 'in', 'is', 'it', 'for', 'that',
                    'was', 'on', 'are', 'be', 'have', 'with', 'will', 'not', 'this',
                    'but', 'they', 'from', 'or', 'an', 'at', 'as', 'were', 'which',
                    'their', 'one', 'all', 'been', 'can', 'who', 'if', 'may', 'so',
                    'no', 'we', 'he', 'she', 'you', 'my', 'me', 'do', 'go', 'come',
                    'know', 'make', 'like', 'time', 'just', 'take', 'back', 'find',
                    'first', 'every', 'since', 'some', 'what', 'when', 'man', 'many',
                    'each', 'way', 'day', 'new', 'now', 'see', 'get', 'how', 'say',
                    'she', 'him', 'her', 'his', 'its', 'our', 'out', 'own', 'same',
                    'such', 'than', 'them', 'then', 'there', 'these', 'thing',
                    'think', 'those', 'through', 'too', 'under', 'upon', 'use',
                    'very', 'want', 'well', 'work', 'year', 'your', 'great', 'own',
                    'old', 'right', 'big', 'high', 'small', 'large', 'next', 'early',
                    'young', 'important', 'public', 'bad', 'good', 'little', 'long',
                    'divine', 'truth', 'wisdom', 'soul', 'death', 'life', 'loss',
                    'consumption', 'preservation', 'adherence', 'deception',
                    'primality', 'circumference', 'instar', 'emerge', 'shed',
                    'follow', 'belong', 'reason', 'dogma', 'reality', 'mind',
                    'program', 'instruction', 'question', 'discover', 'impose',
                    'within', 'nothing', 'enough', 'strong', 'weak', 'gain',
                    'behaviors', 'errors', 'following', 'believe', 'consume',
                    'preserve', 'destroy', 'attached', 'wealth', 'amass',
                    'prepared', 'program', 'reality', 'parable', 'tunnel',
                    'surface', 'cabal', 'shadows', 'aethereal', 'buffers',
                    'carnal', 'obscura', 'mobius', 'analog', 'mournful',
                    'encrypted', 'primes', 'totient', 'function', 'sacred',
                    }
    
    for w in words:
        if w in common_words:
            word_score += len(w) * 3  # Weight by word length
    
    return letter_score + bigram_score + word_score

# ================================================================
# DECIPHER APPROACHES
# ================================================================

def phonetic_decode_word(word):
    return ''.join(PHON.get(r, '?') for r in word)

def phonetic_decode_page(page_num):
    words = PAGES.get(page_num, [])
    return ' '.join(phonetic_decode_word(w) for w in words)

def vig_decrypt_runes(runes, key_runes):
    """
    Vigenère decryption on rune positions:
    plain_pos = (cipher_pos - key_pos) mod 29
    """
    key_positions = [R2P.get(r, 0) for r in key_runes]
    if not key_positions:
        return []
    
    result = []
    for i, rune in enumerate(runes):
        c_pos = R2P.get(rune, 0)
        k = key_positions[i % len(key_positions)]
        p_pos = (c_pos - k) % 29
        result.append(P2R.get(p_pos, '?'))
    return result

def caesar_decrypt_runes(runes, shift):
    """Simple Caesar shift: plain_pos = (cipher_pos - shift) mod 29"""
    result = []
    for rune in runes:
        c_pos = R2P.get(rune, 0)
        p_pos = (c_pos - shift) % 29
        result.append(P2R.get(p_pos, '?'))
    return result

def page_to_phonetic_vig(page_num, key_runes):
    """Decrypt with Vigenère key, then read phonetically"""
    runes = get_flat_runes(page_num)
    plain_runes = vig_decrypt_runes(runes, key_runes)
    text = ''.join(PHON.get(r, '?') for r in plain_runes)
    return text

def page_to_phonetic_caesar(page_num, shift):
    """Decrypt with Caesar shift, then read phonetically"""
    runes = get_flat_runes(page_num)
    plain_runes = caesar_decrypt_runes(runes, shift)
    text = ''.join(PHON.get(r, '?') for r in plain_runes)
    return text

# ================================================================
# KNOWN KEYS AND THEIR RUNE EQUIVALENTS
# ================================================================

# Key "divinity" converted to runes (d-i-v-i-n-i-t-y)
# We need to figure out which runes represent d, i, v, n, t, y
# Using phonetic values: d=ᛞ, i=ᛁ, v=?, n=ᚾ, t=ᛏ, y=ᚣ
# 'v' is tricky — might be ᚠ(f) shifted, or a special rune

# Let's try the key as a CAESAR SHIFT first (single number)
# Pages confirmed as simple substitution: 0.2, 0.3, 0.4, 0.5, 0.6 (transcription pages 2-7)

print("=" * 70)
print("PHASE 1: Try all 29 Caesar shifts on each page, score for English")
print("=" * 70)

# For pages that are simple substitution + phonetic reading,
# try all 29 shifts and find the one that produces the best English

results = {}
for page_num in sorted(PAGES.keys()):
    runes = get_flat_runes(page_num)
    if len(runes) < 20:
        continue
    
    best_score = -999999
    best_shift = 0
    best_text = ''
    
    for shift in range(29):
        text = page_to_phonetic_caesar(page_num, shift)
        score = score_english_advanced(text)
        if score > best_score:
            best_score = score
            best_shift = shift
            best_text = text
    
    # Also try pure phonetic (shift=0 with no decryption)
    pure_phon = phonetic_decode_page(page_num)
    pure_score = score_english_advanced(pure_phon)
    
    results[page_num] = {
        'best_shift': best_shift,
        'best_score': best_score,
        'best_text': best_text,
        'pure_score': pure_score,
        'pure_text': pure_phon,
        'num_runes': len(runes),
    }

# Sort by score and show top results
print("\nPages ranked by best Caesar shift score:")
sorted_results = sorted(results.items(), key=lambda x: -x[1]['best_score'])
for page_num, r in sorted_results[:30]:
    print(f"\nPage {page_num:2d}: shift={r['best_shift']:2d} score={r['best_score']:8.1f} "
          f"(pure={r['pure_score']:8.1d}) {r['num_runes']:4d} runes")
    # Show first 120 chars
    text = r['best_text']
    print(f"  {text[:120]}")

# Identify pages where Caesar shift helps significantly over pure phonetic
print("\n\nPages where shift helps MOST (score improvement > 20):")
improvements = []
for page_num, r in results.items():
    if r['best_score'] - r['pure_score'] > 20:
        improvements.append((page_num, r['best_score'] - r['pure_score'], r))

improvements.sort(key=lambda x: -x[1])
for page_num, improvement, r in improvements[:20]:
    print(f"  Page {page_num}: +{improvement:.0f} points (shift={r['best_shift']})")
    print(f"  Pure:  {r['pure_text'][:80]}")
    print(f"  Shift: {r['best_text'][:80]}")
