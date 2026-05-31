#!/usr/bin/env python3
"""
NEW APPROACH: Use known phonetic pages to determine the substitution pattern.

For phonetic pages, we know the plaintext (from reading runes as sounds).
For those same pages, we know the ciphertext (the raw runes).

If I can find a CONSISTENT mapping from cipher runes to plaintext letters
across the phonetic pages, I can apply that mapping to the non-phonetic pages.

The key insight: if the phonetic pages spell English when read phonetically,
then for those pages:
  cipher_rune → phonetic_value → English_letter

This means each cipher rune maps to its phonetic equivalent.
IF this mapping is CONSISTENT across ALL pages, then the non-phonetic pages
should ALSO spell English when read phonetically.

But the non-phonetic pages DON'T spell English when read phonetically.
This means the mapping CHANGES between pages.

The question is: HOW does the mapping change?

Hypothesis: The cipher is a Vigenère cipher on the runes themselves.
Each page uses a different key, which shifts the rune positions.
After shifting, the runes are read phonetically.

To find the key for each page, I need to know what shift makes the
rune-to-phonetic mapping produce English.

Approach: For each unsolved page, try all 29 shifts. For each shift,
shift all runes, then read phonetically. Score the result for English.
"""
import re

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

PHON = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', '˛z': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', '˛e': 'ea', '˛a': 'io',
}
# Fix the special characters
PHON['ᛉ'] = 'x'
PHON['ᛠ'] = 'ea'
PHON['ᛡ'] = 'io'

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

def get_flat(pn):
    return [r for w in PAGES.get(pn, []) for r in w]

def shift_runes(runes, shift):
    """Apply Caesar shift to rune positions"""
    result = []
    for r in runes:
        c = R2P.get(r, 0)
        p = (c + shift) % 29
        result.append(P2R.get(p, '?'))
    return result

def to_phon(runes):
    return ''.join(PHON.get(r, '?') for r in runes)

PAGE_SOLVED = {3, 8, 9, 10, 11, 14, 72}

# For the phonetic pages, WHAT shift produces pure phonetic reading?
# Answer: shift=0 for confirmed phonetic pages

# Now, let me check: is there a PATTERN to which shift each page uses?
# Maybe the shift = page_number % 29? Or some other page-derived value?

print("Checking if shift pattern relates to page number:")
print("="*70)

# First, verify: all confirmed phonetic pages should have shift=0
for pn in sorted(PAGE_SOLVED):
    runes = get_flat(pn)
    text = to_phon(runes)
    # Score: count English words
    words = set(re.findall(r'[a-z]+', text.lower()))
    eng = {'the','and','of','to','in','is','it','for','that','was','on','are','be',
           'have','with','will','not','this','but','they','from','or','an','at','as',
           'were','which','their','one','all','been','can','who','if','may','so','no',
           'we','he','she','you','my','me','do','go','come','know','make','like','time',
           'just','take','back','find','first','every','since','some','what','when',
           'man','many','each','way','day','divine','truth','wisdom','soul','death',
           'loss','consumption','preservation','adherence','deception','sacred',
           'things','most','nothing','enough','strong','weak'}
    found = words & eng
    print("Page %2d: %2d English words — %s" % (pn, len(found), ', '.join(list(found)[:10])))

# Now try: what if each page's shift equals its index?
print("\n\nTrying shift = page_number:")
for pn in sorted(PAGES.keys())[:20]:
    if pn in PAGE_SOLVED:
        continue
    runes = get_flat(pn)
    if len(runes) < 20:
        continue
    shift = pn % 29
    shifted = shift_runes(runes, shift)
    text = to_phon(shifted)
    words = set(re.findall(r'[a-z]+', text.lower()))
    eng = {'the','and','of','to','in','is','it','for','that','was','on','are','be',
           'have','with','will','not','this','but','they','from','or','an','at','as',
           'were','which','their','one','all','been','can','who','if','may','so','no',
           'we','he','she','you','my','me','do','go','come','know','make','like','time',
           'just','take','back','find','first','every','since','some','what','when',
           'man','many','each','way','day','divine','truth','wisdom','soul','death',
           'loss','consumption','preservation','adherence','deception','sacred',
           'things','most','nothing','enough','strong','weak','instruction','follow',
           'truth','impose','question','discover','program','mind','reality','parable',
           'instar','emerge','shed','circumference','surface','tunnel'}
    found = words & eng
    if len(found) > 3:
        print("Page %2d (shift=%2d): %2d words — %s" % (pn, shift, len(found), ', '.join(list(found)[:8])))
        print("  " + text[:80])

# Try all shifts for each page, find best
print("\n\nBest shift per page (all 29 tried):")
for pn in sorted(PAGES.keys()):
    if pn in PAGE_SOLVED:
        continue
    runes = get_flat(pn)
    if len(runes) < 20:
        continue
    best_shift = 0
    best_count = 0
    best_text = ''
    for shift in range(29):
        shifted = shift_runes(runes, shift)
        text = to_phon(shifted)
        words = set(re.findall(r'[a-z]+', text.lower()))
        eng = {'the','and','of','to','in','is','it','for','that','was','on','are','be',
               'have','with','will','not','this','but','they','from','or','an','at','as',
               'were','which','their','one','all','been','can','who','if','may','so','no',
               'we','he','she','you','my','me','do','go','come','know','make','like','time',
               'just','take','back','find','first','every','since','some','what','when',
               'man','many','each','way','day','divine','truth','wisdom','soul','death',
               'loss','consumption','preservation','adherence','deception','sacred',
               'things','most','nothing','enough','strong','weak','instruction','follow',
               'truth','impose','question','discover','program','mind','reality','parable',
               'instar','emerge','shed','circumference','surface','tunnel','cabal',
               'shadows','aethereal','buffers','void','carnal','obscura','mobius',
               'analog','mournful','encrypted','primes','totient','function','enlightened',
               'innocence','illusion','certainty','struggle','suffering','journey',
               'pilgrimage','shape','within','without','beware','fear','eternal',
               'absolute','relative','necessary','condition','become','aware','behold',
               'seeing','heard','speaking','silence','light','dark','form','chaos',
               'order','pattern','whole','part','beginning','end','infinite',}
        found = words & eng
        if len(found) > best_count:
            best_count = len(found)
            best_shift = shift
            best_text = text
    if best_count > 3:
        print("Page %2d: shift=%2d, %2d words" % (pn, best_shift, best_count))
        print("  " + best_text[:100])
