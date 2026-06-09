import re, json

base = "/opt/data/_agent/workings/derivation-journey-v2"

# ============================================================================
# LAO TZU - Legge translation with "Ch. 1." format
###############################################################################
raw = open(f"{base}/tao-te-ching.txt").read()

# Find where actual content starts (after "PART 1.")
part1_idx = raw.find("PART 1.\n")
if part1_idx < 0:
    part1_idx = raw.find("PART I.\n")
content = raw[part1_idx:] if part1_idx >= 0 else raw

# Split on "Ch. N." pattern
chaps = re.split(r'Ch\.\s+(\d+)\.\s+', content)
print(f"Split into {len(chaps)} parts")

laotzu = {}
if len(chaps) > 1:
    for i in range(1, len(chaps)-1, 2):
        try:
            num = int(chaps[i].strip())
            text = chaps[i+1].strip() if i+1 < len(chaps) else ""
            if 1 <= num <= 81 and text:
                laotzu[num] = text
        except:
            pass

print(f"Extracted {len(laotzu)} chapters")
for n in [1, 10, 30, 50, 70, 81]:
    if n in laotzu:
        print(f"  Ch {n}: {len(laotzu[n])} chars — {laotzu[n][:80]}")

json.dump(laotzu, open(f"{base}/laotzu_chapters.json", "w"))

# ============================================================================
# NIETZSCHE - Fix: use the actual content positions
###############################################################################
raw = open(f"{base}/nietzsche-zarathustra-raw.txt").read()

# Find the real "FIRST PART" (after TOC)
# The TOC has "FIRST PART" at ~31347, actual content at ~31419
# But the parts list shows FIRST PART at 31419, SECOND at 146141, THIRD at 259405
# These are the real positions

# Find prologue
prologue_start = raw.find("When Zarathustra was thirty years old")
if prologue_start < 0:
    prologue_start = raw.find("ZARATHUSTRA was thirty")
if prologue_start < 0:
    prologue_start = 31419  # Known position

print(f"\nNietzsche prologue at: {prologue_start}")

# Find all part markers
part_markers = []
for m in re.finditer(r'(FIRST|SECOND|THIRD|FOURTH)\s+PART', raw):
    if m.start() > 30000:
        part_markers.append((m.start(), m.group().strip().split()[0]))

print(f"Part markers: {part_markers}")

nietzsche = {}
# Prologue
if part_markers:
    nietzsche['PROLOGUE'] = raw[prologue_start:part_markers[0][0]].strip()
    print(f"  PROLOGUE: {len(nietzsche['PROLOGUE'])} chars")

for i, (pos, name) in enumerate(part_markers):
    end = part_markers[i+1][0] if i+1 < len(part_markers) else len(raw)
    text = raw[pos:end].strip()
    nietzsche[name] = text
    print(f"  {name} PART: {len(text)} chars")

json.dump(nietzsche, open(f"{base}/nietzsche_parts.json", "w"))

# ============================================================================
# EPICTETUS - Use the reading file that has clean chapter text
###############################################################################
# The epictetus-chapters-8-53-reading.md has chapters 8-53 already extracted
# For chapters 1-7, use the Gutenberg source
raw = open(f"{base}/epictetus-enchiridion-raw.txt").read()

# Find content start
idx = raw.find("CHAPTER I.\n")
if idx < 0:
    idx = raw.find("CHAPTER I\n")
content = raw[idx:] if idx >= 0 else raw

# Split on chapter markers
chaps = re.split(r'CHAPTER\s+([IVXLC]+)\.\s*\n', content)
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

print(f"Epictetus chapters: {len(epictetus)}")
for n in [1, 10, 30, 52]:
    if n in epictetus:
        print(f"  Ch {n}: {len(epictetus[n])} chars — {epictetus[n][:80]}")

json.dump(epictetus, open(f"{base}/epictetus_chapters.json", "w"))

print("\n=== ALL SOURCES READY ===")
