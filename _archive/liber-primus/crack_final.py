#!/usr/bin/env python3
"""
Final crack attempt: Use word-level matching with the transcription's
word boundaries preserved.

Each rune 'word' in the transcription is a unit. After phonetic reading,
each rune word becomes a phonetic string. The cipher might:
1. Be a simple substitution on rune positions (Caesar shift)
2. Be read phonetically after shifting
3. The resulting phonetic words should match English words

Approach: Preserving word boundaries, try all 29 shifts on each page.
Score by how many rune-words produce valid English words after 
shift + phonetic reading.
"""
import re

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}
P2R = {i: r for i, r in enumerate(RUNES)}

PHON_PAIRS = [
    ('ᚠ', 'f'), ('ᚢ', 'u'), ('ᚣ', 'y'), ('ᚦ', 'th'), ('ᚩ', 'o'), ('ᚪ', 'a'),
    ('ᚫ', 'ae'), ('ᚱ', 'r'), ('ᚳ', 'c'), ('ᚷ', 'g'), ('ᚹ', 'w'), ('ᚻ', 'h'),
    ('ᚾ', 'n'), ('ᛁ', 'i'), ('ᛄ', 'j'), ('ᛇ', 'eo'), ('ᛈ', 'p'), ('ᛉ', 'x'),
    ('ᛋ', 's'), ('ᛏ', 't'), ('ᛒ', 'b'), ('ᛖ', 'e'), ('ᛗ', 'm'), ('ᛚ', 'l'),
    ('ᛝ', 'ng'), ('ᛞ', 'd'), ('ᛟ', 'oe'), ('ᛠ', 'ea'), ('ᛡ', 'io'),
]
PHON = dict(PHON_PAIRS)

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

def shift_word(word, shift):
    """Apply Caesar shift to a rune word, then read phonetically"""
    out = []
    for r in word:
        c = R2P.get(r, 0)
        p = (c + shift) % 29
        sr = P2R.get(p, '?')
        out.append(PHON.get(sr, '?'))
    return ''.join(out)

# Common English words (including archaic forms found in Liber Primus)
ENGLISH_WORDS = {
    # Basic
    'the', 'and', 'of', 'to', 'in', 'is', 'it', 'for', 'that', 'was', 'on', 'are',
    'be', 'have', 'with', 'will', 'not', 'this', 'but', 'they', 'from', 'or', 'an',
    'at', 'as', 'were', 'which', 'their', 'one', 'all', 'been', 'can', 'who', 'if',
    'may', 'so', 'no', 'we', 'he', 'she', 'you', 'my', 'me', 'do', 'go', 'come',
    'know', 'make', 'like', 'time', 'just', 'take', 'back', 'find', 'first', 'every',
    'since', 'some', 'what', 'when', 'man', 'many', 'each', 'way', 'day', 'new',
    'now', 'see', 'get', 'how', 'say', 'him', 'her', 'his', 'its', 'our', 'out',
    'own', 'same', 'such', 'than', 'them', 'then', 'there', 'these', 'thing',
    'those', 'too', 'very', 'want', 'well', 'work', 'year', 'your', 'about',
    'more', 'long', 'old', 'right', 'big', 'high', 'small', 'large', 'next',
    'early', 'little', 'other', 'after', 'over', 'under', 'between', 'through',
    'before', 'should', 'could', 'would', 'must', 'might', 'shall', 'being',
    'having', 'doing', 'going', 'coming', 'making', 'taking', 'finding',
    'following', 'seeming', 'becoming', 'leaving',
    # Philosophical/Library terms
    'divine', 'divinity', 'truth', 'wisdom', 'soul', 'death', 'life', 'loss',
    'circumference', 'instar', 'emerge', 'shed', 'follow', 'belong', 'reason',
    'dogma', 'program', 'instruction', 'question', 'discover', 'impose', 'within',
    'nothing', 'enough', 'strong', 'weak', 'gain', 'behaviors', 'errors',
    'believe', 'preserve', 'destroy', 'attached', 'wealth', 'amass', 'prepared',
    'parable', 'tunnel', 'surface', 'cabal', 'shadows', 'buffers', 'carnal',
    'obscura', 'mobius', 'analog', 'mournful', 'encrypted', 'primes', 'totient',
    'function', 'sacred', 'enlightened', 'innocence', 'illusion', 'certainty',
    'struggle', 'suffering', 'journey', 'pilgrimage', 'shape', 'beware', 'fear',
    'eternal', 'absolute', 'necessary', 'condition', 'become', 'aware', 'seeing',
    'heard', 'speaking', 'silence', 'light', 'dark', 'form', 'void', 'chaos',
    'order', 'pattern', 'whole', 'part', 'beginning', 'end', 'infinite',
    'consumption', 'preservation', 'adherence', 'deception', 'primality',
    'enlighten', 'enlightened',
    # Observed in decoded text (archaic/phonetic spellings)
    'haue', 'cnow', 'thngs', 'weac', 'luc', 'neuer', 'discouer', 'cwestion',
    'nothng', 'preseru', 'consum', 'adheren', 'behauiors', 'dec', 'followng',
    'beleiue', 'agai', 'mference', 'diuinity', 'uoid', 'aethereal', 'encry',
    'pted', 'sac', 'red', 'sa', 'some', 'wiped', 'haue', 'haue',
    # Verbs
    'wage', 'find', 'seek', 'give', 'take', 'come', 'go', 'be', 'have', 'do',
    'say', 'see', 'make', 'think', 'look', 'give', 'tell', 'call', 'try',
    'ask', 'use', 'find', 'get', 'know', 'want', 'seem', 'feel', 'leave',
    'put', 'mean', 'keep', 'let', 'begin', 'show', 'hear', 'play', 'run',
    'move', 'live', 'believe', 'bring', 'happen', 'write', 'provide', 'sit',
    # Nouns
    'man', 'woman', 'child', 'world', 'hand', 'place', 'case', 'week', 'company',
    'system', 'program', 'question', 'work', 'government', 'number', 'night',
    'point', 'home', 'water', 'room', 'mother', 'area', 'money', 'story',
    'fact', 'month', 'lot', 'study', 'book', 'eye', 'job', 'word', 'business',
    'issue', 'side', 'kind', 'head', 'house', 'service', 'friend', 'father',
    'power', 'hour', 'game', 'line', 'end', 'name', 'family', 'others',
    # Adjectives
    'good', 'new', 'first', 'last', 'long', 'great', 'little', 'own', 'other',
    'old', 'right', 'big', 'high', 'different', 'small', 'large', 'next', 'early',
    'young', 'important', 'few', 'public', 'bad', 'same', 'able',
}

PAGE_SOLVED = {3, 8, 9, 10, 11, 14, 72}

print("="*70)
print("WORD-LEVEL Caesar shift cracking on phonetic reading")
print("="*70)

all_results = {}
for pn in sorted(PAGES.keys()):
    if pn in PAGE_SOLVED:
        continue
    words = PAGES.get(pn, [])
    if len(words) < 5:
        continue
    best_sc, best_sh, best_decoded = 0, 0, []
    for shift in range(29):
        decoded = [shift_word(w, shift) for w in words]
        count = sum(1 for d in decoded if d.lower() in ENGLISH_WORDS)
        if count > best_sc:
            best_sc, best_sh, best_decoded = count, shift, decoded
    all_results[pn] = (best_sc, best_sh, best_decoded, len(words))

sorted_r = sorted(all_results.items(), key=lambda x: -x[1][0])
for pn, (sc, sh, decoded, nw) in sorted_r[:40]:
    eng_words = [d for d in decoded if d.lower() in ENGLISH_WORDS]
    print("Page %2d: shift=%2d, %d/%d words match" % (pn, sh, sc, nw))
    if sc > 0:
        print("  English: %s" % ', '.join(eng_words[:15]))
        print("  Full:    %s" % ' '.join(decoded[:15]))
