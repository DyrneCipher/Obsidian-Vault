#!/usr/bin/env python3
"""Check raw images for LSB steganography"""
from PIL import Image
import os

full_dir = '/tmp/iddqd/liber-primus__images--full'
unsolved_dir = '/tmp/iddqd/liber-primus__images--unsolved'

print("LSB Steganography Analysis")
print("="*60)

for fn in ['00.jpg', '01.jpg', '05.jpg', '10.jpg', '50.jpg']:
    for d in [full_dir, unsolved_dir]:
        path = os.path.join(d, fn)
        if not os.path.exists(path):
            continue
        img = Image.open(path)
        w, h = img.size
        pixels = list(img.getdata())
        
        # Extract LSBs
        lsb_r = []
        lsb_g = []
        lsb_b = []
        for p in pixels[:50000]:
            if isinstance(p, tuple) and len(p) >= 3:
                lsb_r.append(str(p[0] & 1))
                lsb_g.append(str(p[1] & 1))
                lsb_b.append(str(p[2] & 1))
            elif isinstance(p, int):
                lsb_r.append(str(p & 1))
        
        def bits_to_text(bits):
            text = ''
            for i in range(0, min(len(bits)-7, 8000), 8):
                byte = int(''.join(bits[i:i+8]), 2)
                if 32 <= byte <= 126:
                    text += chr(byte)
                elif byte == 10 or byte == 13:
                    text += '\n'
                elif byte == 0:
                    text += ' '
                else:
                    text += '.'
            return text[:100]
        
        r_text = bits_to_text(lsb_r)
        g_text = bits_to_text(lsb_g) if lsb_g else ''
        b_text = bits_to_text(lsb_b) if lsb_b else ''
        
        # Count non-random bytes
        r_printable = sum(1 for c in r_text if c.isalpha() or c == ' ')
        g_printable = sum(1 for c in g_text if c.isalpha() or c == ' ') if g_text else 0
        
        print(f"\n{fn} ({d.split('/')[-1]}): {w}x{h}, {os.path.getsize(path)} bytes")
        print(f"  Red LSB:   {r_text[:60]}")
        if g_text:
            print(f"  Green LSB: {g_text[:60]}")
        print(f"  Printable: R={r_printable} G={g_printable}")
        
        # Check if file sizes differ significantly between full and unsolved
        full_path = os.path.join(full_dir, fn)
        unsolved_path = os.path.join(unsolved_dir, fn)
        if os.path.exists(full_path) and os.path.exists(unsolved_path):
            full_size = os.path.getsize(full_path)
            unsolved_size = os.path.getsize(unsolved_path)
            diff = abs(full_size - unsolved_size)
            if diff > 1000:
                print(f"  *** SIZE DIFFERENCE: full={full_size}, unsolved={unsolved_size}, diff={diff}")

# Summary of file sizes
print("\n\nFile size comparison (full vs unsolved):")
for fn in sorted(os.listdir(full_dir)):
    if not fn.endswith('.jpg'):
        continue
    full_path = os.path.join(full_dir, fn)
    unsolved_path = os.path.join(unsolved_dir, fn)
    if not os.path.exists(unsolved_path):
        continue
    fsize = os.path.getsize(full_path)
    usize = os.path.getsize(unsolved_path)
    marker = " ***" if abs(fsize - usize) > 5000 else ""
    print(f"  {fn}: full={fsize:>8}, unsolved={usize:>8}, diff={fsize-usize:>+7}{marker}")
