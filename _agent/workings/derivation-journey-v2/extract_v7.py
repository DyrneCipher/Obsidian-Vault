import re, json

base = "/opt/data/_agent/workings/derivation-journey-v2"

###############################################################################
# LAO T ZU - Manual chapter extraction from Legge translation
###############################################################################
raw = open(f"{base}/tao-te-ching.txt").read()

# The structure is: preamble, then "2. 1." marks Ch2v1, "3. 1." marks Ch3v1, etc
# Chapter 1 starts with "The Tao that can be trodden" after the header text
# Find all verse-1 markers (N. 1.)
verse1_markers = [(0, 1)]  # Ch1 starts at the beginning
for m in re.finditer(r'\n(\d+)\.\s+1\.\s+', raw):
    verse1_markers.append((m.start(1), int(m.group(1))))

# Also find standalone chapter markers like "\n68.\n" that aren't followed by verse numbers
# This catches chapters without verse 1 explicitly marked
for m in re.finditer(r'\n(\d+)\.\s*\n(?!\d)', raw):
    num = int(m.group(1))
    if num not in [n for _, n in verse1_markers] and 1 < num <= 81:
        verse1_markers.append((m.start(1), num))

verse1_markers.sort()
print(f"Found {len(verse1_markers)} potential chapter starts")

laotzu = {}
for i, (pos, num) in enumerate(verse1_markers):
    if num > 81:
        continue
    end = verse1_markers[i+1][0] if i+1 < verse1_markers else len(raw)
    text = raw[pos:end].strip()
    # Remove leading verse numbers
    text = re.sub(r'^(\d+\.\s*)+', '', text).strip()
    if num not in laotzu and text and len(text) > 50:
        laotzu[num] = text

print(f"Extracted {len(laotzu)} chapters")
for n in sorted(laotzu.keys())[:5]:
    print(f"  Ch {n}: {len(laotzu[n])} chars — {laotzu[n][:60]}")
print("...")
for n in sorted(laotzu.keys())[-5:]:
    print(f"  Ch {n}: {len(laotzu[n])} chars — {laotzu[n][:60]}")

json.dump(laotzu, open(f"{base}/laotzu_chapters.json", "w"))

###############################################################################
# EPICTETUS - The Gutenberg file uses "1.  Of things some are in our power..."
# Simple numbered paragraphs, not chapters. Use the pre-chunked reading instead.
###############################################################################
# We'll pass the full text to the subagent and let it find chapters
raw = open(f"{base}/epictetus-enchiridion-raw.txt").read()
# Save it cleanly 
idx = raw.find("1.\n\nOf things")
if idx < 0:
    idx = raw.find("Of things some are")
epitome = raw[idx:] if idx >= 0 else raw

with open(f"{base}/epictetus_full.txt", "w") as f:
    f.write(epitome)
print(f"\nEpictetus full text: {len(epitome)} chars")

###############################################################################
# SHORTNESS OF LIFE - already extracted as JSON
###############################################################################
with open(f"{base}/shortness_chapters.json") as f:
    shortness = json.load(f)
print(f"\nShortness of Life: {len(shortness)} chapters")

###############################################################################
# SUMMARY
###############################################################################
print(f"\n{'='*60}")
print("SOURCE FILES READY:")
print(f"  Seneca Letters:      124 letters extracted (JSON)")
print(f"  Shortness of Life:   {len(shortness)} chapters (JSON)")
print(f"  Marcus Meditations:  12 books (JSON)")
print(f"  Epictetus:           Full text saved")
print(f"  Plutarch Lives:      {list(json.load(open(f'{base}/plutarch_lives.json')).keys())}")
print(f"  Lao Tzu:             {len(laotzu)} chapters (JSON)")
print(f"  Machiavelli Prince:  {len(json.load(open(f'{base}/prince_chapters.json')))} chapters")
print(f"  Nietzsche:           {list(json.load(open(f'{base}/nietzsche_parts.json')).keys())}")
print(f"  Sun Tzu:             {len(json.load(open(f'{base}/suntzu_chapters.json')))} chapters")
print(f"  Clausewitz:          {list(json.load(open(f'{base}/clausewitz_books.json')).keys())}")
