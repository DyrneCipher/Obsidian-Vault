import re, json

base = "/opt/data/_agent/workings/derivation-journey-v2"

###############################################################################
# LAO TZU - Parse Legge translation properly
###############################################################################
raw = open(f"{base}/tao-te-ching.txt").read()

# Content starts after "PART 1." header
idx = raw.find("PART 1.")
if idx >= 0:
    idx = raw.find("\n", idx) + 1
content = raw[idx:]

# The Legge edition uses "Ch. 1." followed by verse numbers
# Actually looking at the text: "Ch. 1. 1. The Tao that can be trodden..."
# So chapter 1 verse 1, chapter 1 verse 2, etc.
# Then "2. 1. All in the world know..." = Chapter 2, verse 1

# Split on chapter boundaries: newline, number, period, space, number, period
# Pattern: \nN. N. where first N is chapter, second is verse
# But we can't easily split on this. Instead:
# Find all "Ch. N." markers
chapter_markers = [(m.start(), int(m.group(1))) for m in re.finditer(r'Ch\.\s+(\d+)\.', content)]
print(f"Found {len(chapter_markers)} chapter markers")

laotzu = {}
for i, (pos, num) in enumerate(chapter_markers):
    end = chapter_markers[i+1][0] if i+1 < len(chapter_markers) else len(content)
    text = content[pos:end].strip()
    # Remove "Ch. N." prefix
    text = re.sub(r'^Ch\.\s+\d+\.\s*', '', text)
    if 1 <= num <= 81 and text:
        if num not in laotzu:  # Take first occurrence
            laotzu[num] = text

print(f"Extracted {len(laotzu)} unique chapters")
for n in [1, 10, 30, 50, 70, 81]:
    if n in laotzu:
        print(f"  Ch {n}: {len(laotzu[n])} chars — {laotzu[n][:60]}")

total = sum(len(v) for v in laotzu.values())
print(f"Total text: {total} chars")

json.dump(laotzu, open(f"{base}/laotzu_chapters.json", "w"))

###############################################################################
# NIETZSCHE - Proper 4-part extraction
###############################################################################
raw = open(f"{base}/nietzsche-zarathustra-raw.txt").read()

# Content starts at 31347 (FIRST PART)
content_start = 31347

# Find all parts (actual content, not TOC)
part_markers = []
for m in re.finditer(r'(FIRST|SECOND|THIRD|FOURTH)\s+PART\.?', raw):
    if m.start() > 30000:
        part_markers.append((m.start(), m.group()))

print(f"\nNietzsche part markers (content): {len(part_markers)}")
for pos, text in part_markers:
    print(f"  {text} at {pos}")

# Extract parts
nietzsche = {}
for i, (pos, name) in enumerate(part_markers):
    end = part_markers[i+1][0] if i+1 < len(part_markers) else len(raw)
    text = raw[pos:end].strip()
    # Clean up name
    clean_name = name.replace('.', '').strip()
    nietzsche[clean_name] = text
    print(f"  {clean_name}: {len(text)} chars")

# Also find prologue within first part
first_part_text = nietzsche.get('FIRST PART', '')
prologue_idx = first_part_text.find("When Zarathustra was thirty")
if prologue_idx >= 0:
    # Find where prologue ends (at "1." or at the first discourse)
    discourse_idx = first_part_text.find("ZARATHUSTRA'S DISCOURSES")
    if discourse_idx < 0:
        discourse_idx = first_part_text.find("I.\n\n")  # First discourse
    
    nietzsche['PROLOGUE'] = first_part_text[prologue_idx:discourse_idx].strip()
    nietzsche['FIRST PART'] = first_part_text[:prologue_idx].strip() + first_part_text[discourse_idx:].strip()
    print(f"  PROLOGUE: {len(nietzsche['PROLOGUE'])} chars")

json.dump(nietzsche, open(f"{base}/nietzsche_parts.json", "w"))

###############################################################################
# EPICTETUS - Direct extraction from Gutenberg text
###############################################################################
raw = open(f"{base}/epictetus-enchiridion-raw.txt").read()

# Skip Gutenberg header
idx = raw.find("CHAPTER I")
content = raw[idx:] if idx >= 0 else raw

# The Gutenberg edition has CHAPTER I. [text] on same line
# Split on "CHAPTER <Roman>."
chaps = re.split(r'CHAPTER\s+([IVXLC]+)\.\s*', content)
print(f"\nEpictetus split: {len(chaps)} parts")

vals = {'I':1,'V':5,'X':10,'L':50,'C':100}
def r2i(s):
    n = 0; p = 0
    for ch in reversed(s.strip()):
        c = vals.get(ch, 0)
        if c < p: n -= c
        else: n += c
        p = c
    return n

epictetus = {}
if len(chaps) > 1:
    for i in range(1, len(chaps)-1, 2):
        num = r2i(chaps[i])
        text = chaps[i+1].strip() if i+1 < len(chaps) else ""
        if num > 0 and text:
            epictetus[num] = text

print(f"Epictetus: {len(epictetus)} chapters")
if not epictetus:
    # Try alternative: chapters start with Roman numeral followed by period and text
    # Maybe they're inline
    for line in content.split('\n')[:200]:
        m = re.match(r'^([IVXLC]+)\.\s+(.+)', line.strip())
        if m:
            num = r2i(m.group(1))
            text = m.group(2)
            if num > 0:
                epictetus[num] = text

print(f"Epictetus (alt method): {len(epictetus)} chapters")
json.dump(epictetus, open(f"{base}/epictetus_chapters.json", "w"))

print("\n=== ALL DONE ===")
