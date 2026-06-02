#!/usr/bin/env python3
"""
LIBER PRIMUS — FROM-SCRATCH SOLVER
Dyrne, June 2026

Rules:
1. NO looking up how others solved it
2. Work from ciphertext + first-principles only
3. Document every dead end and why it failed
4. Build up from simplest pages to hardest

Strategy:
- Page 0.0 = English text (no runes) — skip
- Page 0.1 = Polyalphabetic, key="divinity" — hard, skip for now
- Page 0.2 = "Substitution" — SIMPLE, crack first
- Page 0.3 = "Substitution. Invert Gematria. Key: 3" — SIMPLE with known shift!
- Page 0.4 = "Substitution" — SIMPLE
- Page 0.5 = "Substitution" — SIMPLE (first fully runic page)

PRIORITY: Pages 0.3 and 0.5 — simple substitution, much text, solvable
"""

import re
from collections import Counter

# Load the full corpus
full_corpus = ''
with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
    full_corpus = f.read()

with open('/tmp/iddqd/liber-primus__translation/liber-primus__known-plain-text.txt', 'r') as f:
    full_corpus += f.read()

# All unique runes in corpus
all_runes = set(re.findall(r'[ᚠ-᛿]', full_corpus))
print(f"Unique runes: {len(all_runes)}")
print(f"All: {''.join(sorted(all_runes))}")

# The 29-rune alphabet (removing obvious separators ᛄ and ᛌ)
SEPARATORS = set('ᛄᛌ')
ALPHABET = sorted(all_runes - SEPARATORS)
print(f"\n29-character alphabet ({len(ALPHABET)}): {''.join(ALPHABET)}")

# Standard Elder Futhark order for reference (24 runes):
ELDER = "ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ"

# The 5 extra runes beyond standard 24
extras = [r for r in ALPHABET if r not in ELDER]
standard_in_corpus = [r for r in ALPHABET if r in ELDER]
print(f"\nStandard 24 in corpus: {len(standard_in_corpus)}")
print(f"Extra runes: {extras}")
    
# ================================================================
# STEP 1: Load the master transcription, split by page
# ================================================================

def load_pages():
    """Split the master transcription into pages using % delimiter"""
    with open('/tmp/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt', 'r') as f:
        content = f.read()
    
    # Skip the delimiter definition header
    pages_raw = content.split('%')
    # First chunk is the delimiter definitions
    pages_raw = pages_raw[1:]  # Skip header
    
    pages = {}
    for i, page_text in enumerate(pages_raw):
        if page_text.strip():
            # Extract just the rune words
            runes = re.findall(r'[ᚠ-᛿]+', page_text)
            pages[i] = runes
    
    return pages

pages = load_pages()
print(f"\nLoaded {len(pages)} pages")
for i in sorted(pages.keys())[:10]:
    print(f"  Page {i}: {len(pages[i])} rune words, first few: {pages[i][:5]}")

# ================================================================
# STEP 2: Frequency analysis per page
# ================================================================

def freq_analysis(rune_list, label=""):
    """Frequency analysis of runes in a list"""
    counts = Counter()
    for word in rune_list:
        for rune in word:
            counts[rune] += 1
    total = sum(counts.values())
    print(f"\nFrequency analysis {label} ({total} rune instances):")
    for rune, count in counts.most_common():
        pct = count / total * 100
        # English E=12.7%, T=9.1%, A=8.2%, O=7.5%, I=7.0%, N=6.7%, S=6.3%, H=6.1%, R=6.0%
        bar = '█' * int(pct * 3)
        print(f"  {rune}: {pct:5.1f}% {bar}")

# Analyze full corpus
all_runes_flat = []
for word in re.findall(r'[ᚠ-᛿]+', full_corpus):
    for rune in word:
        if rune not in SEPARATORS:
            all_runes_flat.append(rune)

freq_analysis(all_runes_flat, "FULL CORPUS")

# ================================================================
# STEP 3: Try to crack Page 0.3 (Substitution, Invert Gematria, Key: 3)
# If "Invert Gematria" means cipher = (29 - plain) mod 29, then
# plain = (29 - cipher) mod 29 = invert of cipher
# The "Key: 3" might be an additional shift of 3
# So: plain = (29 - cipher + 3) mod 29 = (32 - cipher) mod 29 = (3 - cipher) mod 29
# OR: plain = cipher + 3 mod 29
# OR: cipher = plain + 3 mod 29 (simple Caesar shift of 3)
# ================================================================

print("\n" + "="*60)
print("ATTEMPTING TO CRACK PAGE 0.3 (Simple Sub, Key: 3)")
print("="*60)

# I don't have page numbers mapped to the index yet.
# Let me use the keys.txt to identify which pages are simple substitution
# and their cipher types.

# From keys.txt:
# 0.0 Substitution. Invert Gematria.
# 0.1 Polyalphabetic Substitution. Key: divinity (23,10,1,10,9,10,16,26)
# 0.2 Substitution.
# 0.3 Substitution. Invert Gematria. Key: 3
# 0.4 Substitution.
# 0.5 Substitution.
# 0.6 Substitution.
# 0.7 - 
# 0.8 -
# 0.9 -
# 0.10 -
# 0.11 -
# 0.12 -
# 0.13 -
# 0.14 -
# 0.15 -
# 0.16 Polyalphabetic Substitution. Key: f(n)=phi(n) for primes

# Pages 0.2-0.6 and 0.13-0.15 are "Substitution" (simple)
# Pages 0.0 and 0.3 are "Invert Gematria" (with known shift values)
# Pages 0.1 and 0.16 are Polyalphabetic (need key)

# From the headlines, the fully confirmed decodes are for pages:
# 0.6 (0.6.0.0, 0.6.1.0, 0.6.2.0, 0.6.2.5, 0.6.2.6)
# 0.9 (0.9.0.0)
# 0.10 (0.10.1.0, 0.10.0.0)
# 0.12 (0.12.1.0)

# The headlines partially decode headlines only, not body text.
# Body text decodes are in known-plain-text.txt

# Known plaintext mapping from known-plain-text.txt (partial):
# Page 0.0 = English (no runes needed, already readable)
# Page 0.3 = THE LOSS OF DIVINITY (headline) — need to check body
# Page 0.5 = First fully runic page — no English translation given

# Let me check what English plaintext exists in the known-plain-text.txt
with open('/tmp/iddqd/liber-primus__translation/liber-primus__known-plain-text.txt', 'r') as f:
    kp = f.read()

# Find all English text (multi-word sequences)
english_lines = []
for line in kp.split('\n'):
    stripped = line.strip()
    # Look for lines that contain actual English words (not X's, not index numbers)
    if stripped and re.match(r'^[A-Z][a-z]', stripped) and len(stripped) > 3:
        english_lines.append(stripped)
    elif stripped and re.match(r'^[A-Z]{2,}$', stripped) and 'X' not in stripped:
        english_lines.append(stripped)

print("\nConfirmed English plaintext segments:")
for line in english_lines[:20]:
    print(f"  {line}")

# ================================================================
# STEP 4: Use confirmed headline decodes to build rune→letter mapping
# From the headlines (parsing by hand):
# 
# 0.6.0.0: ᛚᛄ→AN(2), ᛇᚻᛝᚳᚦᛏᚫᛄᛏᛉᚻ→XXXXXXXXXX, ᛏᚢᛟ→TO(2)
#   Confirmed: A=key4invert25, N=key27invert2, T=key25invert4, O=key21invert8
#   → Polyalphabetic, can't use for simple alphabet derivation
#
# 0.6.2.0: ᚪᛏᛉᛒ→XXXX, ᛗ→A(1), ᚷᛡᛋᛒ→XXXX, ᛉᛇ→XX
#   Confirmed: A=key5invert24
#   → Single rune ᛗ mapping to single letter A, polyalphabetic
#
# 0.6.2.5: ᛞᚩ→AN, ᛟᛏᚦᚫ→KNOW
#   Key: 1,6 / Invert: 28,23 for AN
#   Key: 12,22,1,11 / Invert: 17,7,28,18 for KNOW
#   → Polyalphabetic (different keys per position)
#
# 0.6.2.6: ᚳᚹᛄ→THIS, ᛉᛠ→AN, ᚷᛠᛗ→REAL
#   Key: 26,3,4 / Invert: 3,26,25 for THIS
#   Key: 10,10 / Invert: 19,19 for AN
#   Key: 27,0,1 / Invert: 2,0,28 for REAL
#   → Polyalphabetic
#
# 0.9.0.0: ᚢᚪ→OF, ᚹᛝᚷᛉᛞᚷ→XXXXXX, ᛁᛒᛁ→FOR, ᛇᛏᛒᛁᚣ→XXXXX
#   Key: 23,14 / Invert: 6,15 for OF
#   Key: 19,15,23 / Invert: 10,14,6 for FOR
#   → Polyalphabetic
#
# 0.10.1.0: ᛞᛇ→AN, ᛉᚳᚠᛁᚪᚹᚻᚷ→EPIPHANY
#   Key: 1,26 / Invert: 28,3 for AN
#   Key: 4,8,10,3,13,17,1,20 / Invert: 25,21,19,26,16,12,28,9 for EPIPHANY
#   → Polyalphabetic
#
# KEY OBSERVATION: All confirmed pages are POLYALPHABETIC.
# There are NO confirmed simple-substitution decodes in the headlines!
# 
# This means I can't directly derive the Cicada alphabet ordering from the headlines.
# I need to CRACK a simple-substitution page myself using frequency analysis.
# ================================================================

print("\n" + "="*60)
print("CRACKING STRATEGY")
print("="*60)
print("""
Since all CONFIRMED decodes are polyalphabetic (per-position keys),
I need to CRACK a simple-substitution page from scratch.

For a simple substitution cipher over 29 runes representing English:
1. Each rune consistently maps to one English letter
2. Rune frequencies should mirror English letter frequencies
3. Bigram/trigram patterns should match English

English letter frequency order:
E T A O I N S H R D L C U M W F G Y P B V K J X Q Z

Rune frequency order (from full corpus):
""")

counts = Counter(all_runes_flat)
total = sum(counts.values())
for rune, count in counts.most_common():
    pct = count / total * 100
    print(f"  {rune}: {pct:.2f}%")

print("""
If the corpus is truly polyalphabetic across pages (different shifts per page),
then the OVERALL frequency will be FLAT — which it is (3.0-3.8%).
This means frequency analysis on the full corpus won't work.

BUT: On any SINGLE simple-substitution page, the frequencies should show
English-like distribution within that page's text.

Let me check individual pages for non-uniform frequency distributions.
""")

# Check per-page frequency distributions
pages = load_pages()
for page_num in sorted(pages.keys())[:20]:
    runes_on_page = []
    for word in pages[page_num]:
        for rune in word:
            if rune not in SEPARATORS:
                runes_on_page.append(rune)
    
    if len(runes_on_page) < 20:
        continue
    
    page_counts = Counter(runes_on_page)
    page_total = sum(page_counts.values())
    
    # Calculate chi-squared statistic against uniform distribution
    expected = page_total / 29
    chi_sq = sum((count - expected)**2 / expected for count in page_counts.values())
    
    # Also calculate max frequency ratio (highest/lowest)
    max_count = max(page_counts.values())
    min_count = min(page_counts.values())
    ratio = max_count / min_count if min_count > 0 else float('inf')
    
    if ratio > 2.0:  # Non-uniform enough to be interesting
        print(f"  Page {page_num:2d}: {len(runes_on_page):4d} runes, chi²={chi_sq:6.1f}, max/min ratio={ratio:.1f}")
        top5 = page_counts.most_common(5)
        print(f"    Top 5 runes: {[(r,c) for r,c in top5]}")

print("\nDone initial analysis.")
