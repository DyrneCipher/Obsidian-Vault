#!/usr/bin/env python3
"""Extract individual letters from the complete file for letters 1-124"""
import re

with open('/opt/data/_agent/workings/derivation-journey-v2/seneca-124-letters-complete.txt', 'r') as f:
    content = f.read()

# Find all letter boundaries
letter_starts = {}
for m in re.finditer(r'^LETTER (\d+)\s*$', content, re.MULTILINE):
    num = int(m.group(1))
    letter_starts[num] = m.start()

# Sort and find boundaries
sorted_nums = sorted(letter_starts.keys())
print(f"Found {len(sorted_nums)} letters: {sorted_nums}")

# Check which are missing
all_nums = set(range(1, 125))
missing = all_nums - set(sorted_nums)
print(f"Missing letters: {sorted(missing)}")

# Extract each letter
output_dir = '/opt/data/_agent/workings/derivation-journey-v2/letters_split'
import os
os.makedirs(output_dir, exist_ok=True)

for i, num in enumerate(sorted_nums):
    start = letter_starts[num]
    if i + 1 < len(sorted_nums):
        end = letter_starts[sorted_nums[i+1]]
    else:
        end = len(content)
    letter_text = content[start:end].strip()
    
    # Clean up: skip navigation/header lines
    lines = letter_text.split('\n')
    # Find where "From Seneca to Lucilius" starts or first real content
    clean_lines = []
    found_content = False
    for line in lines:
        if 'From Seneca to Lucilius' in line or 'From SENECA' in line:
            found_content = True
        if found_content:
            clean_lines.append(line)
    
    if not clean_lines:
        clean_lines = lines  # fallback to all lines
    
    with open(os.path.join(output_dir, f'letter-{num:03d}.txt'), 'w') as out:
        out.write('\n'.join(clean_lines))
    print(f'  Letter {num}: {len(clean_lines)} lines')
