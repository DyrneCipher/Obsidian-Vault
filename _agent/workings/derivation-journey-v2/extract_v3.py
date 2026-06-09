import re, json, os

base = "/opt/data/_agent/workings/derivation-journey-v2"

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

###############################################################################
# PLUTARCH LIVES - Alexander, Caesar, Cato the Younger
###############################################################################
raw = open(f"{base}/plutarch-gutenberg-full.txt").read()

# Find actual chapter content (not TOC)
alex_idx = -1
for m in re.finditer(r'\nALEXANDER\n', raw):
    after = raw[m.end():m.end()+300].strip()
    if len(after) > 100 and not after.startswith("CAESAR"):
        alex_idx = m.start()
        break

caesar_idx = -1
for m in re.finditer(r'\nCAESAR\n', raw):
    after = raw[m.end():m.end()+300].strip()
    if len(after) > 100 and not after.startswith("PHOCION") and not after.startswith("ALEXANDER"):
        caesar_idx = m.start()
        break

cato_idx = -1
for m in re.finditer(r'\nCATO THE YOUNGER\n', raw):
    after = raw[m.end():m.end()+300].strip()
    if len(after) > 100 and not after.startswith("AGIS"):
        cato_idx = m.start()
        break

print(f"Plutarch - Alexander: {alex_idx}, Caesar: {caesar_idx}, Cato: {cato_idx}")

lives = {}
indices = [('ALEXANDER', alex_idx), ('CAESAR', caesar_idx), ('CATO', cato_idx)]
indices.sort(key=lambda x: x[1])

for i, (name, start_idx) in enumerate(indices):
    if start_idx < 0:
        continue
    end_idx = indices[i+1][1] if i+1 < len(indices) else len(raw)
    text = raw[start_idx:end_idx].strip()
    lives[name] = text
    print(f"  {name}: {len(text)} chars")

json.dump(lives, open(f"{base}/plutarch_lives.json", "w"))

###############################################################################
# CLAUSEWITZ ON WAR - Book I and Book VIII
###############################################################################
raw = open(f"{base}/clausewitz-onwar-raw.txt").read()
print(f"\nClausewitz: {len(raw)} chars")

# Find book markers - they're probably labeled differently
# Check what "Book" markers exist
for m in re.finditer(r'\bBOOK\s+\w+', raw[:20000]):
    print(f"  {m.group()} at {m.start()}")

# Check further into file
for m in re.finditer(r'\bBOOK\s+\w+', raw):
    if m.start() > 100000:
        print(f"  ... {m.group()} at {m.start()}")
        if m.start() > 800000:
            break
