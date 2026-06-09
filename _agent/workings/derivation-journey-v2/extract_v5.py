import re, json

base = "/opt/data/_agent/workings/derivation-journey-v2"

# ============================================================================
# NIETZSCHE ZARATHUSTRA - Use the later, actual content positions
###############################################################################
raw = open(f"{base}/nietzsche-zarathustra-raw.txt").read()

# Find the real prologue (after TOC)
prologue_idx = raw.find("When Zarathustra was thirty years old")
if prologue_idx < 0:
    prologue_idx = raw.find("ZARATHUSTRA was thirty")
if prologue_idx < 0:
    # Try finding the first part for real
    for m in re.finditer(r'FIRST\s+PART', raw):
        if m.start() > 30000:
            prologue_idx = m.start()
            break

print(f"Nietzsche first content at: {prologue_idx}")

# Find all part markers after 30K
part_positions = []
for m in re.finditer(r'(FIRST|SECOND|THIRD|FOURTH)\s+PART\s*$', raw[m.start():] if False else raw, re.MULTILINE):
    if m.start() > 30000:
        part_positions.append((m.start(), m.group().strip()))

print(f"Part positions (after 30K):")
for pos, text in part_positions:
    print(f"  {text} at {pos}")

# The first "FIRST PART" after 30K is the real content
# But we also want the prologue, which comes before it
# Find "FIRST PART" that's after the prologue text (which starts with "When Zarithustra was thirty")

nietzsche = {}

# Find prologue by the famous opening
for m in re.finditer(r"When Zarathustra was thirty", raw):
    if m.start() > 5000:
        prologue_start = m.start()
        # Find FIRST PART after this
        first_part = raw.find("\nFIRST PART\n", prologue_start)
        if first_part < 0:
            first_part = raw.find("FIRST PART", prologue_start)
        nietzsche['PROLOGUE'] = raw[prologue_start:first_part].strip()
        print(f"  PROLOGUE: {len(nietzsche['PROLOGUE'])} chars (at {prologue_start})")
        break

# Now find the four parts
parts_found = []
for m in re.finditer(r'(FIRST|SECOND|THIRD|FOURTH)\s+PART\s*\n', raw):
    if m.start() > (prologue_start if prologue_start else 0):
        parts_found.append((m.start(), m.group().strip().split()[0]))

print(f"Parts found: {parts_found}")

for i, (pos, name) in enumerate(parts_found):
    end = parts_found[i+1][0] if i+1 < len(parts_found) else len(raw)
    text = raw[pos:end].strip()
    # Use unique key
    key = f"PART {name}"
    nietzsche[key] = text
    print(f"  {key}: {len(text)} chars")

json.dump(nietzsche, open(f"{base}/nietzsche_parts.json", "w"))

# ============================================================================
# LAO TZU - Reprocess from a cleaner position
###############################################################################
raw = open(f"{base}/lao-tzu-tao-raw.txt").read()

# Find where the actual Tao Te Ching text starts (after Gutenberg header)
# Look for "THE TAO TEH KING" or "PART I" or the famous opening
start_markers = [
    "THE TAO TEH KING",
    "Tao Te Ching",
    "THE WAY",
    "A journey of a thousand miles",
    "The Tao that can be told",
    "The Tao that can be spoken",
]

for marker in start_markers:
    idx = raw.find(marker)
    if idx >= 0:
        print(f"\nLao Tzu - found '{marker}' at {idx}")
        content_start = idx
        break
else:
    # Fallback: look for "PART I" or "I. "
    idx = raw.find("PART I")
    if idx >= 0:
        content_start = idx
    else:
        content_start = 500  # Skip Gutenberg header

content = raw[content_start:]
print(f"Content starts at: {content_start}")
print(f"Content preview: {content[:200]}")

# Now split into chapters - most editions number them sequentially
# Try "I. " "II. " "III. " etc.
chaps = re.split(r'\s([IVXLC]+)\.\s', content)
print(f"\nRoman numeral split: {len(chaps)} parts")

laotzu = {}
vals = {'I':1,'V':5,'X':10,'L':50,'C':100}
def r2i(s):
    n = 0; p = 0
    for ch in reversed(s.strip()):
        c = vals.get(ch, 0)
        if c < p: n -= c
        else: n += c
        p = c
    return n

if len(chaps) > 2:
    for i in range(1, len(chaps)-1, 2):
        num = r2i(chaps[i])
        text = chaps[i+1].strip()
        if 1 <= num <= 81 and text and len(text) > 20:
            laotzu[num] = text

print(f"Roman numeral chapters: {len(laotzu)}")

# If Roman didn't work well, try the Mitchell translation format
if len(laotru) < 10:
    # Many translations just use "1." "2." etc.
    chaps = re.split(r'\n(\d+)\.\s*\n', content)
    if len(chaps) > 2:
        for i in range(1, len(chaps)-1, 2):
            try:
                num = int(chaps[i].strip())
                text = chaps[i+1].strip()
                if 1 <= num <= 81 and text:
                    laotzu[num] = text
            except:
                pass

print(f"Total chapters: {len(laotzu)}")
if laotzu:
    for n in [1, 10, 40, 81]:
        if n in laotzu:
            print(f"  Ch {n}: {len(laotzu[n])} chars — {laotzu[n][:80]}")

json.dump(laotzu, open(f"{base}/laotzu_chapters.json", "w"))

# ============================================================================
# EPICTETUS - Extract from the cleanest available source
###############################################################################
# The epictetus-chapters-8-53-reading.md has already-extracted chapter text
# Use the Gutenberg source directly
raw = open(f"{base}/epictetus-enchiridion-raw.txt").read()
print(f"\nEpictetus: {len(raw)} chars")

# Find CHAPTER I
idx = raw.find("CHAPTER I\n")
if idx < 0:
    idx = raw.find("CHAPTER I.")
content = raw[idx:] if idx >= 0 else raw

chaps = re.split(r'CHAPTER\s+([IVXLC]+)\.\s*\n', content)
print(f"Split: {len(chaps)} parts")

epictetus = {}
for i in range(1, len(chaps)-1, 2):
    num = r2i(chaps[i])
    text = chaps[i+1].strip() if i+1 < len(chaps) else ""
    if num > 0 and text:
        epictetus[num] = text

print(f"Chapters: {len(epictetus)}")
if epictetus:
    for n in [1, 10, 30, 52]:
        if n in epictetus:
            print(f"  Ch {n}: {len(epictetus[n])} chars — {epictetus[n][:80]}")

json.dump(epictetus, open(f"{base}/epictetus_chapters.json", "w"))

print("\n=== ALL DONE ===")
