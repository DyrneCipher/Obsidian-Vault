import re, json

vals = {'I':1,'V':5,'X':10,'L':50,'C':100}

def roman_to_int(s):
    s = s.strip().rstrip('.')
    n = 0
    p = 0
    for ch in reversed(s):
        c = vals.get(ch, 0)
        if c < p:
            n -= c
        else:
            n += c
        p = c
    return n

# ============================================================================
# MACHIAVELLI THE PRINCE - "CHAPTER I. HOW MANY KINDS..." format
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/machiavelli-prince-raw.txt").read()
# Find "CHAPTER I."
idx = raw.find("CHAPTER I.")
content = raw[idx:] if idx >= 0 else raw

# Split on "CHAPTER <Roman>." pattern
chaps = re.split(r'CHAPTER\s+([IVXLC]+)\.\s+', content)
prince_chapters = {}
if len(chaps) > 1:
    for i in range(1, len(chaps)-1, 2):
        num = roman_to_int(chaps[i])
        text = chaps[i+1].strip() if i+1 < len(chaps) else ""
        if 1 <= num <= 26 and text:
            prince_chapters[num] = text

print(f"Machiavelli: {len(prince_chapters)} chapters (1-{max(prince_chapters.keys()) if prince_chapters else 0})")
json.dump(prince_chapters, open("/opt/data/_agent/workings/derivation-journey-v2/prince_chapters.json", "w"))

# ============================================================================
# SUN TZU ART OF WAR - "Chapter I. Laying Plans" format
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/sun-tzu-art-war-raw.txt").read()
idx = raw.find("Chapter I.")
content = raw[idx:] if idx >= 0 else raw

chaps = re.split(r'Chapter\s+([IVXLC]+)\.\s+', content)
suntzu_chapters = {}
if len(chaps) > 1:
    for i in range(1, len(chaps)-1, 2):
        num = roman_to_int(chaps[i])
        text = chaps[i+1].strip() if i+1 < len(chaps) else ""
        if 1 <= num <= 13 and text:
            suntzu_chapters[num] = text

print(f"Sun Tzu: {len(suntzu_chapters)} chapters")
json.dump(suntzu_chapters, open("/opt/data/_agent/workings/derivation-journey-v2/suntzu_chapters.json", "w"))

# ============================================================================
# PLUTARCH LIVES - Use the full Gutenberg file
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/plutarch-gutenberg-full.txt").read()
print(f"\nPlutarch full file: {len(raw)} chars")
# Find Alexander
alex_idx = raw.find("LIFE OF ALEXANDER")
if alex_idx < 0:
    alex_idx = raw.find("ALEXANDER")
caesar_idx = raw.find("LIFE OF CAESAR")
if caesar_idx < 0:
    caesar_idx = raw.find("CAESAR\n")
cato_idx = raw.find("CATO THE YOUNGER")
if cato_idx < 0:
    cato_idx = raw.find("CATO.\n")

print(f"Alexander at: {alex_idx}, Caesar at: {caesar_idx}, Cato at: {cato_idx}")

lives = {}
for name, start_idx in [('ALEXANDER', alex_idx), ('CAESAR', caesar_idx), ('CATO', cato_idx)]:
    if start_idx >= 0:
        # End at next life or end of file
        end_idx = len(raw)
        for other_name, other_idx in [('ALEXANDER', alex_idx), ('CAESAR', caesar_idx), ('CATO', cato_idx)]:
            if other_idx > start_idx and other_idx < end_idx:
                end_idx = other_idx
        text = raw[start_idx:end_idx].strip()
        lives[name] = text
        print(f"  {name}: {len(text)} chars")

json.dump(lives, open("/opt/data/_agent/workings/derivation-journey-v2/plutarch_lives.json", "w"))

# ============================================================================
# CLAUSEWITZ ON WAR - Book I + Book VIII
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/clausewitz-onwar-raw.txt").read()
print(f"\nClausewitz file: {len(raw)} chars")

# Find books
book1_idx = raw.find("BOOK THE FIRST")
print(f"Book THE FIRST at: {book1_idx}")
if book1_idx < 0:
    book1_idx = raw.find("BOOK I")
    print(f"Book I at: {book1_idx}")

book2_idx = raw.find("BOOK THE SECOND", book1_idx + 20) if book1_idx >= 0 else -1
print(f"Book THE SECOND at: {book2_idx}")

book8_idx = raw.find("BOOK THE EIGHTH")
if book8_idx < 0:
    book8_idx = raw.find("BOOK VIII", book1_idx + 100)
book9_idx = raw.find("BOOK THE NINTH", book8_idx + 20) if book8_idx >= 0 else -1
print(f"Book THE EIGHTH at: {book8_idx}, Book THE NINTH at: {book9_idx}")

clausewitz = {}
if book1_idx >= 0 and book2_idx >= 0:
    clausewitz['BOOK I'] = raw[book1_idx:book2_idx].strip()
    print(f"  Book I: {len(clausewitz['BOOK I'])} chars")
if book8_idx >= 0:
    end = book9_idx if book9_idx >= 0 else book8_idx + 300000
    clausewitz['BOOK VIII'] = raw[book8_idx:end].strip()
    print(f"  Book VIII: {len(clausewitz['BOOK VIII'])} chars")

json.dump(clausewitz, open("/opt/data/_agent/workings/derivation-journey-v2/clausewitz_books.json", "w"))

# ============================================================================
# NIETZSCHE ZARATHUSTRA - Split by speeches/sections within parts
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/nietzsche-zarathustra-raw.txt").read()
print(f"\nNietzsche Zarathustra: {len(raw)} chars")

# Split by "Zarathustra's Speeches" or by numbered sections
# The Gutenberg Prologue + 4 parts with many short chapters
# Find prologue
prologue_idx = raw.find("ZARATHUSTRA'S PROLOGUE")
if prologue_idx < 0:
    prologue_idx = raw.find("PROLOGUE")

# Split by speech markers like "1.", "2." after prologue
parts = re.split(r'(FIRST PART|SECOND PART|THIRD PART|FOURTH PART)', raw)
nietzsche = {}
if len(parts) > 1:
    for i in range(1, len(parts)-1, 2):
        name = parts[i].strip()
        text = parts[i+1].strip() if i+1 < len(parts) else ""
        nietzsche[name] = text
        print(f"  {name}: {len(text)} chars")

# Also extract prologue separately
if prologue_idx >= 0:
    first_part_idx = raw.find("FIRST PART", prologue_idx)
    if first_part_idx >= 0:
        nietzsche['PROLOGUE'] = raw[prologue_idx:first_part_idx].strip()
        print(f"  PROLOGUE: {len(nietzsche['PROLOGUE'])} chars")

json.dump(nietzsche, open("/opt/data/_agent/workings/derivation-journey-v2/nietzsche_parts.json", "w"))

print("\n=== ALL SOURCES EXTRACTED ===")
