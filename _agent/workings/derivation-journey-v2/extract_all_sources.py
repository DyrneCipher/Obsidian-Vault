import re, json, os

# ============================================================================
# SOURCE 1: MACHIAVELLI THE PRINCE - Extract all 26 chapters
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/machiavelli-prince-raw.txt").read()
start_idx = raw.find("THE PRINCE\n")
content = raw[start_idx:] if start_idx >= 0 else raw

# Split on chapter markers
chaps = re.split(r'\n([IVXLC]+)\.\s*', content)
prince_chapters = {}
vals = {'I':1,'V':5,'X':10,'L':50,'C':100}

def roman_to_int(s):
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

if len(chaps) > 1:
    for i in range(1, len(chaps)-1, 2):
        num = roman_to_int(chaps[i].strip())
        text = chaps[i+1].strip()
        if num > 0 and text:
            prince_chapters[num] = text

print(f"Machiavelli: {len(prince_chapters)} chapters")
json.dump(prince_chapters, open("/opt/data/_agent/workings/derivation-journey-v2/prince_chapters.json", "w"))

# ============================================================================
# SOURCE 2: SUN TZU ART OF WAR - Extract all 13 chapters
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/sun-tzu-art-war-raw.txt").read()
start_idx = raw.find("I.")
content = raw[start_idx:] if start_idx >= 0 else raw

chaps = re.split(r'\n([IVXLC]+)\.\s+', content)
suntzu_chapters = {}
if len(chaps) > 1:
    for i in range(1, len(chaps)-1, 2):
        num = roman_to_int(chaps[i].strip())
        text = chaps[i+1].strip()
        if 1 <= num <= 13 and text:
            suntzu_chapters[num] = text

print(f"Sun Tzu: {len(suntzu_chapters)} chapters")
json.dump(suntzu_chapters, open("/opt/data/_agent/workings/derivation-journey-v2/suntzu_chapters.json", "w"))

# ============================================================================
# SOURCE 3: LAO TZU TAO TE CHING - Extract all 81 chapters
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/lao-tzu-tao-raw.txt").read()
start_idx = raw.find("CHAPTER")
content = raw[start_idx:] if start_idx >= 0 else raw

# Try Roman numeral chapters
chaps = re.split(r'CHAPTER\s+([IVXLC]+)', content)
laotzu_chapters = {}
if len(chaps) > 1:
    for i in range(1, len(chaps)-1, 2):
        num = roman_to_int(chaps[i].strip())
        text = chaps[i+1].strip() if i+1 < len(chaps) else ""
        if 1 <= num <= 81 and text:
            laotzu_chapters[num] = text

# If Roman didn't work, try decimal
if len(laotzu_chapters) < 10:
    chaps = re.split(r'\n(\d+)[\.\s]', content)
    if len(chaps) > 1:
        for i in range(1, len(chaps)-1, 2):
            try:
                num = int(chaps[i].strip())
                text = chaps[i+1].strip() if i+1 < len(chaps) else ""
                if 1 <= num <= 81 and text:
                    laotzu_chapters[num] = text
            except:
                pass

print(f"Lao Tzu: {len(laotzu_chapters)} chapters")
json.dump(laotzu_chapters, open("/opt/data/_agent/workings/derivation-journey-v2/laotzu_chapters.json", "w"))

# ============================================================================
# SOURCE 4: PLUTARCH LIVES - Extract Alexander, Caesar, Cato
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/plutarch-lives.txt").read()
plutarch = {}
for name in ['ALEXANDER', 'CAESAR', 'CATO THE YOUNGER']:
    idx = raw.find(name)
    if idx >= 0:
        end_idx = len(raw)
        for next_name in ['ALEXANDER', 'CAESAR', 'CATO THE YOUNGER']:
            if next_name != name:
                ni = raw.find(next_name, idx + len(name))
                if ni >= 0 and ni < end_idx:
                    end_idx = ni
        plutarch[name] = raw[idx:end_idx].strip()

print(f"Plutarch: {list(plutarch.keys())} Lives")
json.dump(plutarch, open("/opt/data/_agent/workings/derivation-journey-v2/plutarch_lives.json", "w"))

# ============================================================================
# SOURCE 5: NIETZSCHE ZARATHUSTRA - Extract structure
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/nietzsche-zarathustra-raw.txt").read()
parts = re.split(r'(FIRST|SECOND|THIRD|FOURTH)\s+PART', raw)
nietzsche = {}
if len(parts) > 1:
    for i in range(1, len(parts)-1, 2):
        name = parts[i].strip()
        text = parts[i+1].strip() if i+1 < len(parts) else ""
        nietzsche[name] = text

print(f"Nietzsche Zarathustra: {list(nietzsche.keys())} parts")
json.dump(nietzsche, open("/opt/data/_agent/workings/derivation-journey-v2/nietzsche_parts.json", "w"))

# ============================================================================
# SOURCE 6: CLAUSEWITZ ON WAR - Extract Book I and Book VIII
# ============================================================================
raw = open("/opt/data/_agent/workings/derivation-journey-v2/clausewitz-onwar-raw.txt").read()
clausewitz = {}
for book_name in ['BOOK I', 'BOOK VIII', 'BOOK 1', 'BOOK 8']:
    idx = raw.find(book_name)
    if idx >= 0:
        end_idx = len(raw)
        for next_book in ['BOOK II', 'BOOK IX', 'BOOK 2', 'BOOK 9', 'THE END']:
            ni = raw.find(next_book, idx + len(book_name))
            if ni >= 0 and ni < end_idx:
                end_idx = ni
        clausewitz[book_name] = raw[idx:end_idx].strip()
        break

# Try finding BOOK I specifically
book1_idx = raw.find("BOOK THE FIRST")
if book1_idx >= 0:
    book2_idx = raw.find("BOOK THE SECOND", book1_idx + 20)
    if book2_idx >= 0:
        clausewitz['BOOK I'] = raw[book1_idx:book2_idx].strip()

print(f"Clausewitz On War: {list(clausewitz.keys())}")
json.dump(clausewitz, open("/opt/data/_agent/workings/derivation-journey-v2/clausewitz_books.json", "w"))

print("\n=== ALL SOURCES EXTRACTED ===")
