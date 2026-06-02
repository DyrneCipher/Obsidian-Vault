#!/usr/bin/env python3
"""Deep analysis of full vs unsolved image differences"""
from PIL import Image
import os, struct

full_dir = '/tmp/iddqd/liber-primus__images--full'
unsolved_dir = '/tmp/iddqd/liber-primus__images--unsolved'

print("Deep Image Analysis: Full vs Unsolved")
print("="*60)

# For the most dramatic size difference (page 10), compare pixel-by-pixel
for fn in ['10.jpg', '13.jpg', '01.jpg']:
    full_path = os.path.join(full_dir, fn)
    unsolved_path = os.path.join(unsolved_dir, fn)
    
    if not os.path.exists(full_path) or not os.path.exists(unsolved_path):
        continue
    
    full_img = Image.open(full_path)
    unsolved_img = Image.open(unsolved_path)
    
    print(f"\n{fn}:")
    print(f"  Full:     {full_img.size} {full_img.mode} {os.path.getsize(full_path)} bytes")
    print(f"  Unsolved: {unsolved_img.size} {unsolved_img.mode} {os.path.getsize(unsolved_path)} bytes")
    
    # Check for metadata differences
    full_exif = full_img.info if hasattr(full_img, 'info') else {}
    unsolved_exif = unsolved_img.info if hasattr(unsolved_img, 'info') else {}
    print(f"  Full info keys:     {list(full_exif.keys())}")
    print(f"  Unsolved info keys: {list(unsolved_exif.keys())}")
    
    # Check JPEG quality/compression
    if 'dpi' in full_exif:
        print(f"  Full DPI: {full_exif['dpi']}")
    if 'dpi' in unsolved_exif:
        print(f"  Unsolved DPI: {unsolved_exif['dpi']}")
    
    # Check for appended data after JPEG EOF
    with open(full_path, 'rb') as f:
        f.seek(-100, 2)  # last 100 bytes
        tail = f.read()
        # Check for JPEG end marker FFD9
        if b'\xff\xd9' in tail:
            idx = tail.rfind(b'\xff\xd9')
            after_eof = tail[idx+2:]
            if after_eof and after_eof != b'\x00' * len(after_eof):
                print(f"  *** DATA AFTER JPEG EOF in full: {len(after_eof)} bytes")
                print(f"      First 50 bytes: {after_eof[:50]}")
    
    with open(unsolved_path, 'rb') as f:
        f.seek(-100, 2)
        tail = f.read()
        if b'\xff\xd9' in tail:
            idx = tail.rfind(b'\xff\xd9')
            after_eof = tail[idx+2:]
            if after_eof and after_eof != b'\x00' * len(after_eof):
                print(f"  *** DATA AFTER JPEG EOF in unsolved: {len(after_eof)} bytes")

# Check the byte strings file for hidden data
byte_strings_path = '/tmp/iddqd/byte-strings/byte-strings'
if os.path.exists(byte_strings_path):
    with open(byte_strings_path, 'r') as f:
        content = f.read()
    print(f"\n\nByte strings file: {len(content)} bytes")
    print(content[:500])

# Check for patterns in file sizes
print("\n\nFile size analysis:")
sizes = []
for fn in sorted(os.listdir(full_dir)):
    if not fn.endswith('.jpg'):
        continue
    fp = os.path.join(full_dir, fn)
    up = os.path.join(unsolved_dir, fn)
    if not os.path.exists(up):
        continue
    fs = os.path.getsize(fp)
    us = os.path.getsize(up)
    diff = fs - us
    ratio = fs / us if us > 0 else 0
    sizes.append((fn, fs, us, diff, ratio))

# Sort by absolute difference
sizes.sort(key=lambda x: -abs(x[3]))
print("Top 10 size differences:")
for fn, fs, us, diff, ratio in sizes[:10]:
    print(f"  {fn}: full={fs:>8} unsolved={us:>8} diff={diff:>+8} ratio={ratio:.2f}x")
