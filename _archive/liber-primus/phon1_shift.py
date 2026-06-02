#!/usr/bin/env python3
"""
Use known plaintext pages to derive the cipher alphabet,
then test on unknown pages.

Page 3 is confirmed phonetic. We know:
- Ciphertext (runes): ᛋ ᚩ ᛗ ᛖ | ᚹ ᛁ ᛋ ᛞ ᚩ ᛗ | ᚦ ᛖ | ...
- Plaintext (English): s  o  m  e | w  i  s  d  o  m | t  h | ...

This gives us 25+ rune-to-letter mappings.
The question: does this mapping work for other pages?
"""
import re

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

def get_flat(pn):
    return [r for w in PAGES.get(pn, []) for r in w]

# PHONETIC PAGES with known plaintext
phon_pages = {
    3: {
        'runes': get_flat(3),
        'text': 'somewisdomtheprimesaresacredthetotientfunctionissacredallthingsshouldbeencryptedknowthisshadowsaetherealbuffersvoidcarnalaetherealformmobiusanalogvoidmournfueallaetherealcabaleneatnotalltheprimessomesacredtotientfunctionissacredallthingsshouldbeencryptedknowthisshadowsaetherealbuffersvoidcarnalaetherealformmobiusanalogvoidmournfueallaetherealcabal'
    },
    # Add page 8
    8: {
        'runes': get_flat(8),
        'text': 'thelossofthediwinaecircumterencopracticesthreebehawiourswhichcausethelossofthediwinaeconsumptionweconsumetolotmuchbeausewebeleeuethetollowingtwoerrorswithinthedeceptionwedonolthaleenoughlorthereisnotenough'
    },
}

# Simplify: for page 3, align runes with known text
page3_runes = get_flat(3)
page3_phonetic = ''.join({
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', 'ᛡ': 'io',
}.get(r, '?') for r in page3_runes)

# The known plaintext for page 3 (from my earlier decoding):
page3_known = "somewisdomtheprimesaresacredthetotientfunctionissacredallthingsshouldbeencryptedknowthisshadowsaetherealbuffersvoidcarnalobscuraformmobiusanalogvoidmournfulaetherealcabal"

print("Page 3 analysis:")
print("Runes: %d" % len(page3_runes))
print("Phonetic: %s" % page3_phonetic[:60])
print("Known text: %s" % page3_known[:60])

# Now: for each rune, what English letter does it produce?
# Build a mapping from rune_position → English_letter
# Then for non-phonetic pages, the PLAINTEXT at position i is the letter
# that the rune at position i maps to through this cipher

# But wait — the cipher IS the phonetic mapping for page 3.
# For other pages, either:
# A) The same mapping works (but the text isn't English because it was encoded differently)
# B) The mapping is shifted/changed per page

# Let me test hypothesis A: apply the phonetic mapping to EVERY page
# and see if ANY page besides the known ones produces English

PHON = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', 'ᛡ': 'io',
}

def simplify_phon(text):
    """Simplify phonetic text to approximate English letters"""
    text = text.replace('th', 't').replace('ng', 'n').replace('eo', 'e')
    text = text.replace('ae', 'a').replace('oe', 'o').replace('ea', 'e')
    text = text.replace('io', 'i')
    return text

# The phonetic mapping has multi-char outputs (th, ng, eo, etc.)
# This means we can't do a simple 1-to-1 alignment
# But we CAN simplify to single chars and treat the cipher as:
# Each rune → one English letter (the first or most common sound)

PHON1 = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 't', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'a', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'e', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'n', 'ᛞ': 'd', 'ᛟ': 'o', 'ᛠ': 'e', 'ᛡ': 'i',
}

# Verify: apply PHON1 to page 3, compare with known text simplified
page3_phon1 = ''.join(PHON1.get(r, '?') for r in page3_runes)
page3_known_simple = page3_known.replace('th', 't').replace('ng', 'n')

print("\nSimplified alignment:")
print("PHON1:  %s" % page3_phon1[:60])
print("Known:  %s" % page3_known_simple[:60])

# Count matching characters
matches = sum(1 for a, b in zip(page3_phon1, page3_known_simple) if a == b)
total = min(len(page3_phon1), len(page3_known_simple))
print("Matches: %d/%d (%.1f%%)" % (matches, total, matches/total*100))

# If the match rate is high, the PHON1 mapping IS the cipher alphabet
# and the non-phonetic pages just use a SHIFTED version of this mapping

# Now try all 29 shifts of PHON1 on each page
print("\n\nTrying all 29 shifts of PHON1 mapping on each page:")
print("="*70)

ENGLISH_WORDS = {
    'the','and','of','to','in','is','it','for','that','was','on','are','be',
    'have','with','will','not','this','but','they','from','or','an','at','as',
    'were','which','their','one','all','been','can','who','if','may','so','no',
    'we','he','she','you','my','me','do','go','come','know','make','like','time',
    'just','take','back','find','first','every','since','some','what','when',
    'man','many','each','way','day','divine','truth','wisdom','soul','death',
    'loss','things','most','nothing','enough','strong','weak','follow','belong',
    'reason','instruction','question','discover','impose','within','program',
    'mind','reality','parable','instar','emerge','shed','circumference',
    'consumption','preservation','adherence','deception','sacred','primality',
    'enlightened','illusion','journey','struggle','cabal','shadows','aethereal',
    'buffers','void','carnal','form','analog','mournful','encrypted','primes',
    'totient','function','haue','cnow','thngs','weac','luc','neuer','wiped',
    'wage','seek','give','call','try','ask','use','seem','feel','leave','put',
}

def score_page(text):
    """Count English words in text (including substrings)"""
    text = text.lower()
    score = 0
    for w in ENGLISH_WORDS:
        if w in text:
            score += len(w)
    return score

best_results = {}
for pn in sorted(PAGES.keys()):
    runes = get_flat(pn)
    if len(runes) < 30:
        continue
    best_sc, best_shift, best_text = 0, 0, ''
    for shift in range(29):
        # Shift rune positions, then apply PHON1
        shifted_text = []
        for r in runes:
            rp = R2P.get(r, 0)
            shifted_rp = (rp + shift) % 29
            shifted_rune = P2R.get(shifted_rp, '?')
            shifted_text.append(PHON1.get(shifted_rune, '?'))
        text = ''.join(shifted_text)
        sc = score_page(text)
        if sc > best_sc:
            best_sc, best_shift, best_text = sc, shift, text
    best_results[pn] = (best_sc, best_shift, best_text, len(runes))

sorted_r = sorted(best_results.items(), key=lambda x: -x[1][0])
for pn, (sc, sh, text, n) in sorted_r[:30]:
    marker = " ***" if sc > 100 else ""
    print("Page %2d: shift=%2d, score=%d%s" % (pn, sh, sc, marker))
    print("  %s" % text[:80])
