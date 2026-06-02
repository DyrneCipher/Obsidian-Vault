#!/usr/bin/env python3
"""
CODEBOOK CIPHER ATTACK.

Hypothesis: Each unique rune word maps to a specific English word.
This is a codebook/nomenclator cipher, not a substitution cipher.

If true:
- The same rune word always maps to the same English word
- Different rune words map to different English words
- The "key" is the codebook (rune_word → english_word mapping)
- Some rune words are "nulls" (carry no meaning)

Approach:
1. Count unique rune words per page
2. Compare word frequency patterns with English text
3. Look for repeated patterns across pages
4. Try to build a partial codebook from the known phonetic pages
"""
import re
from collections import Counter

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')

with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    content = f.read()
PAGES_RAW = content.split('%')[1:]
PAGES = {i: re.findall(r'[ᚠ-᛿]+', pt) for i, pt in enumerate(PAGES_RAW) if pt.strip()}

# Analyze word-level patterns
print("="*70)
print("CODEBOOK ANALYSIS")
print("="*70)

# Count unique words per page
print("\nUnique rune words per page:")
for pn in sorted(PAGES.keys())[:25]:
    words = PAGES[pn]
    unique = len(set(words))
    total = len(words)
    ratio = unique / total if total > 0 else 0
    print("  Page %2d: %3d total, %3d unique, ratio=%.2f" % (pn, total, unique, ratio))

# Find words that appear on multiple pages (potential codebook entries)
print("\n\nRune words appearing on 4+ pages:")
all_words = {}
for pn in sorted(PAGES.keys()):
    for w in PAGES[pn]:
        if w not in all_words:
            all_words[w] = set()
        all_words[w].add(pn)

multi_page = {w: pages for w, pages in all_words.items() if len(pages) >= 4}
for w in sorted(multi_page.keys(), key=lambda x: -len(multi_page[x]))[:30]:
    print("  %s: pages %s" % (w, sorted(multi_page[w])))

# For the known phonetic pages, what are the most common words?
print("\n\nMost common rune words on phonetic pages:")
phon_words = Counter()
for pn in [3, 8, 9, 10, 11, 14, 72]:
    for w in PAGES.get(pn, []):
        phon_words[w] += 1

for w, c in phon_words.most_common(20):
    phon = ''.join({'ᚠ':'f','ᚢ':'u','ᚣ':'y','ᚦ':'th','ᚩ':'o','ᚪ':'a','ᚫ':'ae','ᚱ':'r','ᚳ':'c','ᚷ':'g','ᚹ':'w','ᚻ':'h','ᚾ':'n','ᛁ':'i','ᛄ':'j','ᛇ':'eo','ᛈ':'p','ᛉ':'x','ᛋ':'s','ᛏ':'t','ᛒ':'b','ᛖ':'e','ᛗ':'m','ᛚ':'l','ᛝ':'ng','ᛞ':'d','ᛟ':'oe','ᛠ':'ea','ᛡ':'io'}.get(r,'?') for r in w)
    print("  %s (%s): %d occurrences" % (w, phon, c))

# Check: do the same rune words appear on non-phonetic pages?
print("\n\nDo phonetic page words appear on non-phonetic pages?")
phon_word_set = set(phon_words.keys())
for pn in [0, 1, 2, 4, 5, 6, 7]:
    page_words = set(PAGES.get(pn, []))
    overlap = page_words & phon_word_set
    print("  Page %2d: %d/%d words overlap with phonetic pages" % (pn, len(overlap), len(page_words)))
    if overlap:
        examples = list(overlap)[:5]
        for w in examples:
            phon = ''.join({'ᚠ':'f','ᚢ':'u','ᚣ':'y','ᚦ':'th','ᚩ':'o','ᚪ':'a','ᚫ':'ae','ᚱ':'r','ᚳ':'c','ᚷ':'g','ᚹ':'w','ᚻ':'h','ᚾ':'n','ᛁ':'i','ᛄ':'j','ᛇ':'eo','ᛈ':'p','ᛉ':'x','ᛋ':'s','ᛏ':'t','ᛒ':'b','ᛖ':'e','ᛗ':'m','ᛚ':'l','ᛝ':'ng','ᛞ':'d','ᛟ':'oe','ᛠ':'ea','ᛡ':'io'}.get(r,'?') for r in w)
            print("    %s (%s)" % (w, phon))
