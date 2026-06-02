#!/usr/bin/env python3
"""Find the Caesar shift for each page, using phonetic reading"""
import re

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

PHON = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 'th', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'ae', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'eo', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'ng', 'ᛞ': 'd', 'ᛟ': 'oe', 'ᛠ': 'ea', 'ᛡ': 'io',
}

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

def get_flat(pn):
    return [r for w in PAGES.get(pn, []) for r in w]

def shift_and_read(pn, shift):
    """Shift runes by given amount, then read phonetically"""
    result = []
    for r in get_flat(pn):
        c = R2P.get(r, 0)
        p = (c + shift) % 29
        shifted_rune = P2R.get(p, '?')
        result.append(PHON.get(shifted_rune, '?'))
    return ''.join(result)

ENG_WORDS = {
    'the','and','of','to','in','is','it','for','that','was','on','are','be',
    'have','with','will','not','this','but','they','from','or','an','at','as',
    'were','which','their','one','all','been','can','who','if','may','so','no',
    'we','he','she','you','my','me','do','go','come','know','make','like','time',
    'just','take','back','find','first','every','since','some','what','when',
    'man','many','each','way','day','divine','truth','wisdom','soul','death',
    'loss','consumption','preservation','adherence','deception','sacred',
    'things','most','nothing','enough','strong','weak','instruction','follow',
    'impose','question','discover','program','mind','reality','parable',
    'instar','emerge','shed','circumference','surface','tunnel','cabal',
    'shadows','buffers','void','carnal','form','analog','mournful',
    'encrypted','primes','totient','function','enlightened','innocence',
    'illusion','certainty','struggle','suffering','journey','pilgrimage',
    'shape','within','beware','fear','eternal','absolute','necessary',
    'condition','become','aware','seeing','heard','speaking','silence',
    'light','dark','chaos','order','pattern','whole','part','beginning',
    'end','infinite','belong','reason','dogma','believe','preserve',
    'destroy','attached','wealth','amass','prepared','totient','mobius',
    'obscura','aethereal','cnow','thngs','haue','weac','luc','neuer',
    'discouer','cwestion','nothng','preseru','consum','adheren','behauiors',
    'dec','followng','beleiue','agai','primality','circu','mference',
}

def count_eng_words(text):
    words = set(re.findall(r'[a-z]+', text.lower()))
    found = words & ENG_WORDS
    return len(found), found

PAGE_SOLVED = {3, 8, 9, 10, 11, 14, 72}

print("Finding best Caesar shift for each page")
print("="*70)

results = {}
for pn in sorted(PAGES.keys()):
    if pn in PAGE_SOLVED:
        continue
    n_runes = len(get_flat(pn))
    if n_runes < 20:
        continue
    best_s, best_shift, best_text, best_words = 0, 0, '', set()
    for shift in range(29):
        text = shift_and_read(pn, shift)
        count, words = count_eng_words(text)
        if count > best_s:
            best_s, best_shift, best_text, best_words = count, shift, text, words
    results[pn] = (best_s, best_shift, best_text, best_words, n_runes)

sorted_r = sorted(results.items(), key=lambda x: -x[1][0])
for pn, (sc, shift, text, words, n) in sorted_r[:30]:
    print("Page %2d: shift=%2d, words=%2d, %d runes" % (pn, shift, sc, n))
    print("  Words: %s" % ', '.join(list(words)[:12]))
    print("  Text:  %s" % text[:100])
    print()
