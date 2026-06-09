import re, json

base = "/opt/data/_agent/workings/derivation-journey-v2"

# ============================================================================
# CLAUSEWITZ ON WAR - Proper extraction
# ============================================================================
raw = open(f"{base}/clausewitz-onwar-raw.txt").read()
print(f"Clausewitz: {len(raw)} chars")

# Find actual Book I content (after the TOC section)
# Look for the pattern: "BOOK I" followed by chapter content, not TOC entries
# The TOC has lines like "BOOK I ...... 1" with dots
# Actual content has "BOOK I." or "BOOK I\n" followed by text

# Find all BOOK I occurrences after position 10000
book_positions = []
for m in re.finditer(r'BOOK\s+(I|II|III|IV|V|VI|VII|VIII)[\.\s]', raw):
    if m.start() > 10000:
        book_positions.append((m.start(), m.group()))
        
print("Book positions after TOC:")
for pos, text in book_positions[:16]:
    context = raw[pos:pos+100].replace('\n', ' ')
    print(f"  {text} at {pos}: {context}")

# Extract Book I and Book VIII
book1_pos = None
book8_pos = None
book2_pos = None
book9_pos = None

for pos, text in book_positions:
    if 'I' in text and 'II' not in text and 'IV' not in text and 'VI' not in text and 'VIII' not in text and book1_pos is None:
        book1_pos = pos
    elif 'II' in text and 'III' not in text and book2_pos is None:
        book2_pos = pos
    elif 'VIII' in text and book8_pos is None:
        book8_pos = pos
    elif text.strip() == 'BOOK IX' or 'BOOK IX' in text:
        if book9_pos is None:
            book9_pos = pos

print(f"\nBook I at: {book1_pos}")
print(f"Book II at: {book2_pos} (end of Book I)")
print(f"Book VIII at: {book8_pos}")
print(f"Book IX at: {book9_pos} (end of Book VIII)")

clausewitz = {}
if book1_pos and book2_pos:
    clausewitz['BOOK I'] = raw[book1_pos:book2_pos].strip()
    print(f"  Book I: {len(clausewitz['BOOK I'])} chars")
if book8_pos:
    end = book9_pos if book9_pos else book8_pos + 500000
    clausewitz['BOOK VIII'] = raw[book8_pos:end].strip()
    print(f"  Book VIII: {len(clausewitz['BOOK VIII'])} chars")

json.dump(clausewitz, open(f"{base}/clausewitz_books.json", "w"))

# ============================================================================
# NIETZSCHE ZARATHUSTRA - Proper extraction
# ============================================================================
raw = open(f"{base}/nietzsche-zarathustra-raw.txt").read()
print(f"\nNietzsche: {len(raw)} chars")

# Find prologue
prologue_idx = -1
for m in re.finditer(r"ZARATHUSTRA['']?S\s+PROLOGUE", raw):
    prologue_idx = m.start()
    break
if prologue_idx < 0:
    for m in re.finditer(r'PROLOGUE', raw[:5000]):
        prologue_idx = m.start()
        break

print(f"Prologue at: {prologue_idx}")

# Find parts
part_positions = []
for m in re.finditer(r'(FIRST|SECOND|THIRD|FOURTH)\s+PART', raw):
    part_positions.append((m.start(), m.group().strip()))
    
print(f"Parts found: {part_positions}")

nietzsche = {}
if prologue_idx >= 0 and part_positions:
    nietzsche['PROLOGUE'] = raw[prologue_idx:part_positions[0][0]].strip()
    print(f"  PROLOGUE: {len(nietzsche['PROLOGUE'])} chars")

for i, (pos, name) in enumerate(part_positions):
    end = part_positions[i+1][0] if i+1 < len(part_positions) else len(raw)
    text = raw[pos:end].strip()
    nietzsche[name] = text
    print(f"  {name}: {len(text)} chars")

json.dump(nietzsche, open(f"{base}/nietzsche_parts.json", "w"))

# ============================================================================
# LAO TZU - Verify chapters extracted properly
###############################################################################
with open(f"{base}/laotzu_chapters.json") as f:
    laotzu = json.load(f)
print(f"\nLao Tzu: {len(laotzu)} chapters")
for n in [1, 10, 30, 50, 70, 81]:
    key = str(n)
    if key in laotzu:
        text = laotzu[key]
        print(f"  Ch {n}: {len(text)} chars — {text[:80]}")

# Check total chars
total = sum(len(v) for v in laotzu.values())
print(f"Total Tao Te Ching text: {total} chars")
