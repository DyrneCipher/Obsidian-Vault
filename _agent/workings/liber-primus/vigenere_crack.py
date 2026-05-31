#!/usr/bin/env python3
"""
LIBER PRIMUS — IMPROVED CRACKER
Key insight: The phonetic pages confirm the 29-rune alphabet.
For non-phonetic pages, the cipher is likely a RUNE SUBSTITUTION
(where each rune is replaced by another rune) which, when read
phonetically, produces English.

So the approach is:
1. For each page, try all 29 Caesar shifts on the rune positions
2. After shifting, read the resulting runes phonetically  
3. The correct shift should produce readable English

But I was already trying this. The issue is my English scoring.

Let me try a DIFFERENT approach: instead of frequency analysis,
use the KNOWN phonetic pages as a training set to learn which
rune positions correspond to which English sounds, then apply
that mapping to the unknown pages.
"""

import re, math
from collections import Counter

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

PHON = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', '˛a': 'io',
}

# Fix the ˛a character
PHON['ᛡ'] = 'io'

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

def get_flat_runes(pn):
    return [r for w in PAGES.get(pn, []) for r in w]

def vig_decrypt(runes, key_positions):
    result = []
    for i, rune in enumerate(runes):
        c = R2P.get(rune, 0)
        k = key_positions[i % len(key_positions)]
        p = (c - k) % 29
        result.append(P2R.get(p, '?'))
    return result

def to_phonetic(runes):
    return ''.join(PHON.get(r, '?') for r in runes)

def english_word_score(text):
    """Count common English words in text"""
    words = set(re.findall(r'[a-z]+', text.lower()))
    
    common = {
        'the', 'and', 'of', 'to', 'in', 'is', 'it', 'for', 'that', 'was',
        'on', 'are', 'be', 'have', 'with', 'will', 'not', 'this', 'but',
        'they', 'from', 'or', 'an', 'at', 'as', 'were', 'which', 'their',
        'one', 'all', 'been', 'can', 'who', 'if', 'may', 'so', 'no', 'we',
        'he', 'she', 'you', 'my', 'me', 'do', 'go', 'come', 'know', 'make',
        'like', 'time', 'just', 'take', 'back', 'find', 'first', 'every',
        'since', 'some', 'what', 'when', 'man', 'many', 'each', 'way',
        'day', 'new', 'now', 'see', 'get', 'him', 'her', 'his', 'its',
        'our', 'out', 'own', 'same', 'such', 'than', 'them', 'then',
        'there', 'these', 'thing', 'think', 'those', 'too', 'very',
        'want', 'well', 'work', 'year', 'your', 'also', 'how', 'say',
        'she', 'about', 'more', 'long', 'great', 'old', 'right', 'big',
        'high', 'small', 'large', 'next', 'early', 'young', 'little',
        'own', 'other', 'after', 'over', 'under', 'between', 'through',
        'before', 'should', 'could', 'would', 'must', 'might', 'shall',
        'being', 'having', 'doing', 'going', 'coming', 'making', 'taking',
        'finding', 'following', 'seeming', 'becoming', 'leaving',
        'enlightened', 'innocence', 'illusion', 'certainty', 'struggle',
        'suffering', 'reality', 'pilgrimage', 'journey', 'discovery',
        'divine', 'divinity', 'truth', 'wisdom', 'soul', 'death', 'life',
        'loss', 'primality', 'circumference', 'instar', 'emerge', 'shed',
        'follow', 'belong', 'reason', 'dogma', 'program', 'instruction',
        'question', 'discover', 'impose', 'within', 'nothing', 'enough',
        'strong', 'weak', 'gain', 'behaviors', 'errors', 'believe',
        'preserve', 'destroy', 'attached', 'wealth', 'amass', 'prepared',
        'parable', 'tunnel', 'surface', 'cabal', 'shadows', 'aethereal',
        'buffers', 'carnal', 'obscura', 'mobius', 'analog', 'mournful',
        'encrypted', 'primes', 'totient', 'function', 'sacred',
        'consumption', 'preservation', 'adherence', 'deception',
    }
    
    found = words & common
    return len(found), found

# ================================================================
# NEW APPROACH: Polyalphabetic Vigenère on PHONETIC READING
# ================================================================

# Instead of shifting rune positions, what if the cipher works on
# the phonetic values themselves?
# 
# Each rune produces a phonetic sound (f, u, th, o, a, ae, r, c, g, w,
# h, n, i, j, eo, p, x, s, t, b, e, m, l, ng, d, oe, ea, io)
#
# If I group these into single-character units:
# f→f, u→u, th→t (simplified), o→o, a→a, ae→a, r→r, c→c/k, g→g, w→w,
# h→h, n→n, i→i, j→j, eo→e, p→p, x→x, s→s, t→t, b→b, e→e, m→m,
# l→l, ng→n, d→d, oe→o, ea→e, io→i
#
# Then each rune maps to a phonetic letter, and the cipher might be
# a Vigenère on those letters!

PHON_SIMPLE = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 't', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'a', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'e', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'n', 'ᛞ': 'd', 'ᛟ': 'o', 'ᛠ': 'e', '˛a': 'i',
}
PHON_SIMPLE['ᛡ'] = 'i'

ALPHABET_26 = 'abcdefghijklmnopqrstuvwxyz'
CHAR_TO_NUM = {c: i for i, c in enumerate(ALPHABET_26)}
NUM_TO_CHAR = {i: c for i, c in enumerate(ALPHABET_26)}

def phonetic_sequence(page_num):
    """Convert page to simplified phonetic sequence"""
    runes = get_flat_runes(page_num)
    return ''.join(PHON_SIMPLE.get(r, '?') for r in runes)

def vig_decrypt_phonetic(phon_text, key):
    """Vigenère decrypt on phonetic text"""
    key_nums = [CHAR_TO_NUM.get(c, 0) for c in key.lower()]
    if not key_nums:
        return phon_text
    
    result = []
    key_idx = 0
    for c in phon_text:
        if c in CHAR_TO_NUM:
            c_num = CHAR_TO_NUM[c]
            k = key_nums[key_idx % len(key_nums)]
            p_num = (c_num - k) % 26
            result.append(NUM_TO_CHAR[p_num])
            key_idx += 1
        else:
            result.append(c)
    return ''.join(result)

# Try common Cicada-related keys on all pages
CYBER_KEYS = [
    'divinity', 'prime', 'cicada', 'truth', 'wisdom', 'chaos', 'magick',
    'enlighten', 'spirit', 'sacred', 'gnosis', 'hidden', 'secret',
    'liber', 'primus', 'pagus', 'illusion', 'divine', 'aeon',
    'encryption', 'number', 'futhark', 'rune', 'sigil',
    'patience', 'journey', 'pilgrim', 'path', 'gate',
    'consume', 'preserve', 'follow', 'belong', 'emerge',
    'instar', 'shed', 'surface', 'tunnel', 'circumference',
    'nothing', 'everything', 'existence', 'being', 'becoming',
    'apollo', 'athena', 'mercury', 'hermes', 'loki',
    'agrippa', 'trithemius', 'dee', 'crowley',
]

print("=" * 70)
print("PHASE 2 — Vigenère decryption on phonetic reading with common keys")
print("=" * 70)

PAGE_IS_PHONETIC = {3, 8, 9, 10, 11, 14, 72}

best_results = {}
for page_num in sorted(PAGES.keys()):
    if page_num in PAGE_IS_PHONETIC:
        continue  # Already solved
    
    runes = get_flat_runes(page_num)
    if len(runes) < 20:
        continue
    
    phon = phonetic_sequence(page_num)
    
    best_score = 0
    best_key = ''
    best_text = ''
    
    for key in CYBER_KEYS:
        decrypted = vig_decrypt_phonetic(phon, key)
        score, words = english_word_score(decrypted)
        if score > best_score:
            best_score = score
            best_key = key
            best_text = decrypted
    
    # Also try pure phonetic with no key
    pure_score, pure_words = english_word_score(phon)
    if pure_score > best_score:
        best_score = pure_score
        best_key = '(pure phonetic)'
        best_text = phon
    
    best_results[page_num] = {
        'key': best_key,
        'score': best_score,
        'text': best_text,
        'n_runes': len(runes),
    }

# Show best results
sorted_results = sorted(best_results.items(), key=lambda x: -x[1]['score'])
for page_num, r in sorted_results[:25]:
    print(f"\nPage {page_num:2d}: key={r['key']:15s} words={r['score']:3d} ({r[\"n_runes\"]:4d} runes)")
    print(f"  {r['text'][:120]}")

# Now for the pages with highest scores, try to improve by examining
# what keys produce the most English-like text
print("\n\n" + "=" * 70)
print("Detailed analysis of top-scoring pages:")
print("=" * 70)

for page_num, r in sorted_results[:10]:
    phon = phonetic_sequence(page_num)
    print(f"\n--- Page {page_num} (best key: {r['key']}, words: {r['score']}) ---")
    print(f"Pure phonetic: {phon[:100]}")
    
    # Show results for top 5 keys
    key_scores = []
    for key in CYBER_KEYS:
        dec = vig_decrypt_phonetic(phon, key)
        sc, w = english_word_score(dec)
        if sc > 0:
            key_scores.append((sc, key, dec))
    
    key_scores.sort(reverse=True)
    for sc, key, dec in key_scores[:5]:
        print(f"  {key:15s} (score={sc:2d}): {dec[:80]}")
