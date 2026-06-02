#!/usr/bin/env python3
"""Vigenere crack on phonetic reading - clean version"""
import re
from collections import Counter

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
PHON = {
    'ᚠ': 'f', 'ᚢ': 'u', 'ᚣ': 'y', 'ᚦ': 't', 'ᚩ': 'o', 'ᚪ': 'a',
    'ᚫ': 'a', 'ᚱ': 'r', 'ᚳ': 'c', 'ᚷ': 'g', 'ᚹ': 'w', 'ᚻ': 'h',
    'ᚾ': 'n', 'ᛁ': 'i', 'ᛄ': 'j', 'ᛇ': 'e', 'ᛈ': 'p', 'ᛉ': 'x',
    'ᛋ': 's', 'ᛏ': 't', 'ᛒ': 'b', 'ᛖ': 'e', 'ᛗ': 'm', 'ᛚ': 'l',
    'ᛝ': 'n', 'ᛞ': 'd', 'ᛟ': 'o', 'ᛠ': 'e', 'ᛡ': 'i',
}
with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

def get_flat(pn):
    return [r for w in PAGES.get(pn, []) for r in w]
def to_phon(pn):
    return ''.join(PHON.get(r, '') for r in get_flat(pn))

ALPHA = 'abcdefghijklmnopqrstuvwxyz'
C2N = {c: i for i, c in enumerate(ALPHA)}
N2C = {i: c for i, c in enumerate(ALPHA)}

def vig_dec(phon, key):
    kn = [C2N.get(c, 0) for c in key.lower()]
    if not kn: return phon
    result = []
    ki = 0
    for c in phon:
        if c in C2N:
            p = (C2N[c] - kn[ki % len(kn)]) % 26
            result.append(N2C[p])
            ki += 1
        else:
            result.append(c)
    return ''.join(result)

def word_score(text):
    words = set(re.findall(r'[a-z]+', text.lower()))
    common = {
        'the','and','of','to','in','is','it','for','that','was','on','are','be',
        'have','with','will','not','this','but','they','from','or','an','at','as',
        'were','which','their','one','all','been','can','who','if','may','so','no',
        'we','he','she','you','my','me','do','go','come','know','make','like','time',
        'just','take','back','find','first','every','since','some','what','when',
        'man','many','each','way','day','new','now','see','get','him','her','his',
        'its','our','out','own','same','such','than','them','then','there','these',
        'thing','those','too','very','want','well','work','year','your','about',
        'more','long','old','right','high','small','large','next','early','little',
        'other','after','over','under','between','through','before','should','could',
        'would','must','might','shall','being','having','doing','going','coming',
        'making','taking','finding','seeming','becoming','leaving','enlightened',
        'divine','divinity','truth','wisdom','soul','death','life','loss','circumference',
        'instar','emerge','shed','follow','belong','reason','dogma','program',
        'instruction','question','discover','impose','within','nothing','enough',
        'strong','weak','gain','behaviors','errors','believe','preserve','destroy',
        'attached','wealth','amass','prepared','parable','tunnel','surface','cabal',
        'shadows','buffers','carnal','obscura','mobius','analog','mournful',
        'encrypted','primes','totient','function','sacred','consumption',
        'preservation','adherence','deception','primality','illusion','journey',
        'struggle','suffering','reality','pilgrimage','self','innocence','certainty',
    }
    found = words & common
    return len(found), found

PAGE_SOLVED = {3, 8, 9, 10, 11, 14, 72}

KEYS = [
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
    'thoth', 'anubis', 'osiris', 'isis', 'horus',
    'solomon', 'temple', 'mercury', 'sulfur', 'salt',
    'philosopher', 'stone', 'elixir', 'athanor',
    'binah', 'chokmah', 'kether', 'tiphereth', 'yesod',
    'qliphoth', 'tree', 'life', 'death',
    'alpha', 'omega', 'first', 'last', 'beginning',
    'water', 'fire', 'earth', 'air',
    'sun', 'moon', 'star', 'planet', 'sphere',
    'triangle', 'square', 'circle', 'point', 'line',
    'above', 'below', 'between', 'beyond', 'within',
    'create', 'destroy', 'transform', 'transmute',
    'ascend', 'descend', 'invoke', 'evoke', 'banish',
    'love', 'will', 'silence', 'light',
    'zarathustra', 'eternal', 'recurrence',
    'apollonian', 'dionysian', 'power',
    'stoic', 'ataraxia', 'logos',
    'tao', 'way', 'virtue', 'action', 'inaction',
    'debt', 'sin', 'guilt', 'good', 'evil',
    'eternal', 'return', 'power',
    'consume', 'consumer', 'consumption',
    'preserve', 'preservation',
    'adhere', 'adherence',
    'deceive', 'deception',
    'enlighten', 'enlightened',
    'divine', 'divinity',
    'prime', 'primes', 'primality',
    'sacred',
    'truth',
    'wisdom',
    'journey',
    'pilgrim', 'pilgrimage',
]

print("Vigenere on phonetic reading with esoteric keys")
print("="*70)

results = {}
for pn in sorted(PAGES.keys()):
    if pn in PAGE_SOLVED: continue
    runes = get_flat(pn)
    if len(runes) < 20: continue
    phon = to_phon(pn)
    best_s, best_k, best_t = 0, '', ''
    for key in KEYS:
        dec = vig_dec(phon, key)
        s, w = word_score(dec)
        if s > best_s:
            best_s, best_k, best_t = s, key, dec
    pure_s, pure_w = word_score(phon)
    if pure_s > best_s:
        best_s, best_k, best_t = pure_s, '(pure)', phon
    results[pn] = (best_s, best_k, best_t, len(runes))

sorted_r = sorted(results.items(), key=lambda x: -x[1][0])
for pn, (sc, key, text, n) in sorted_r[:30]:
    print("Page %2d: [%-15s] words=%2d (%4d runes)" % (pn, key, sc, n))
    print("  " + text[:120])
