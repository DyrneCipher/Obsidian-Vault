import re, json

with open("/opt/data/_agent/workings/derivation-journey-v2/seneca-letters-complete-clean.txt", "r") as f:
    content = f.read()

# Extract all 124 letters
letters = {}
pattern = r'LETTER\s+(\d+)\s*\n={20,}'
starts = [(m.start(), int(m.group(1))) for m in re.finditer(pattern, content)]
starts.sort()

for i, (pos, num) in enumerate(starts):
    end = starts[i+1][0] if i+1 < len(starts) else len(content)
    text = content[pos:end].strip()
    # Remove header line
    text = re.sub(r'^LETTER\s+\d+\s*\n={20,}\s*\n', '', text)
    # Remove commentary
    for marker in ['Breaking It Down:', 'Key Takeaways', 'Next up:', 'Primary Source:']:
        idx = text.find(marker)
        if idx > 0:
            text = text[:idx]
    letters[num] = text.strip()

# Check
print(f"Extracted {len(letters)} letters")
for n in [1, 10, 30, 60, 90, 120, 121, 122, 123, 124]:
    if n in letters:
        print(f"  Letter {n}: {len(letters[n])} chars")

with open("/opt/data/_agent/workings/derivation-journey-v2/seneca_124_letters.json", "w") as f:
    json.dump(letters, f)
print("\nSaved to seneca_124_letters.json")
