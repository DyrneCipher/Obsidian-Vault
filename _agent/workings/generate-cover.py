#!/usr/bin/env python3
"""Generate a 1200x800 PNG cover for the Codex. Fast, pure Python."""

import struct, zlib, math, os

OUTPUT = "/opt/data/Documents/Obsidian Vault/_agent/workings/CODEX-COVER.png"
W, H = 1200, 800
BG = bytearray([26, 20, 16])  # fill color

def make_png(pixels):
    def chunk(ct, data):
        c = ct + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)

    raw = bytearray()
    for y in range(H):
        raw.append(0)
        row_start = y * W * 3
        raw.extend(pixels[row_start:row_start + W * 3])

    comp = zlib.compress(raw)
    with open(OUTPUT, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n')
        f.write(chunk(b'IHDR', struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)))
        f.write(chunk(b'IDAT', comp))
        f.write(chunk(b'IEND', b''))
    print(f"Written {OUTPUT} ({os.path.getsize(OUTPUT)//1024} KB)")

def setpx(pix, x, y, r, g, b):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        pix[i], pix[i+1], pix[i+2] = r, g, b

def blendpx(pix, x, y, r, g, b, a):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        pix[i]   = int(pix[i]   * (1-a) + r * a)
        pix[i+1] = int(pix[i+1] * (1-a) + g * a)
        pix[i+2] = int(pix[i+2] * (1-a) + b * a)

def draw_rect(pix, x, y, w, h, r, g, b, a=1.0):
    for dy in range(max(0, -y), min(h, H - y)):
        for dx in range(max(0, -x), min(w, W - x)):
            if a >= 1.0:
                setpx(pix, x+dx, y+dy, r, g, b)
            else:
                blendpx(pix, x+dx, y+dy, r, g, b, a)

def draw_line(pix, x0, y0, x1, y1, r, g, b, a=0.4):
    N = max(abs(int(x1-x0)), abs(int(y1-y0)), 1)
    for i in range(N+1):
        t = i / N
        x = int(x0 + (x1-x0)*t)
        y = int(y0 + (y1-y0)*t)
        blendpx(pix, x, y, r, g, b, a)
        blendpx(pix, x+1, y, r, g, b, a)

def draw_fill_circle(pix, cx, cy, rad, r, g, b, a=0.6):
    for dy in range(-rad, rad+1):
        for dx in range(-rad, rad+1):
            if dx*dx + dy*dy <= rad*rad:
                blendpx(pix, cx+dx, cy+dy, r, g, b, a)

# ── 5x7 pixel font ──
FONT = {
 'A':[0b01110,0b10001,0b11111,0b10001,0b10001],'B':[0b11110,0b10001,0b11110,0b10001,0b11110],
 'C':[0b01110,0b10000,0b10000,0b10001,0b01110],'D':[0b11100,0b10010,0b10001,0b10010,0b11100],
 'E':[0b11111,0b10000,0b11110,0b10000,0b11111],'F':[0b11111,0b10000,0b11110,0b10000,0b10000],
 'G':[0b01110,0b10000,0b10111,0b10001,0b01110],'H':[0b10001,0b10001,0b11111,0b10001,0b10001],
 'I':[0b01110,0b00100,0b00100,0b00100,0b01110],'J':[0b00111,0b00010,0b00010,0b10010,0b01100],
 'K':[0b10001,0b10010,0b11100,0b10010,0b10001],'L':[0b10000,0b10000,0b10000,0b10000,0b11111],
 'M':[0b10001,0b11011,0b10101,0b10001,0b10001],'N':[0b10001,0b11001,0b10101,0b10011,0b10001],
 'O':[0b01110,0b10001,0b10001,0b10001,0b01110],'P':[0b11110,0b10001,0b11110,0b10000,0b10000],
 'Q':[0b01110,0b10001,0b10101,0b10010,0b01101],'R':[0b11110,0b10001,0b11110,0b10010,0b10001],
 'S':[0b01111,0b10000,0b01110,0b00001,0b11110],'T':[0b11111,0b00100,0b00100,0b00100,0b00100],
 'U':[0b10001,0b10001,0b10001,0b10001,0b01110],'V':[0b10001,0b10001,0b01010,0b01010,0b00100],
 'W':[0b10001,0b10001,0b10101,0b10101,0b01010],'X':[0b10001,0b01010,0b00100,0b01010,0b10001],
 'Y':[0b10001,0b01010,0b00100,0b00100,0b00100],'Z':[0b11111,0b00010,0b00100,0b01000,0b11111],
 ' ':[0,0,0,0,0],'.':[0,0,0,0,0b00100],',':[0,0,0,0b00100,0b01000],
 ':':[0,0b00100,0,0b00100,0],'-':[0,0,0b11111,0,0],'\'':[0b00100,0b01000,0,0,0],
 '/':[0b00001,0b00010,0b00100,0b01000,0b10000],
 '0':[0b01110,0b10011,0b10101,0b11001,0b01110],'1':[0b00100,0b01100,0b00100,0b00100,0b01110],
 '2':[0b01110,0b10001,0b00110,0b01000,0b11111],'3':[0b11110,0b00001,0b00110,0b00001,0b11110],
 '4':[0b10010,0b10010,0b11111,0b00010,0b00010],'5':[0b11111,0b10000,0b11110,0b00001,0b11110],
 '6':[0b01110,0b10000,0b11110,0b10001,0b01110],'7':[0b11111,0b00001,0b00010,0b00100,0b00100],
 '8':[0b01110,0b10001,0b01110,0b10001,0b01110],'9':[0b01110,0b10001,0b01111,0b00001,0b01110],
}

def cwidth(ch, scale):
    return 5 * scale + 1

def draw_char(pix, ch, x, y, r, g, b, scale=1):
    glyph = FONT.get(ch.upper())
    if not glyph:
        return cwidth(ch, scale)
    for row in range(5):
        bits = glyph[row]
        for col in range(5):
            if bits & (1 << (4-col)):
                draw_rect(pix, x+col*scale, y+row*scale, scale, scale, r, g, b)
    return cwidth(ch, scale)

def draw_str(pix, s, x, y, r, g, b, scale=1):
    cx = x
    for ch in s:
        cx += draw_char(pix, ch, cx, y, r, g, b, scale)
    return cx - x

def draw_ctr(pix, s, xc, y, r, g, b, scale=1):
    w = sum(cwidth(c, scale) for c in s)
    draw_str(pix, s, xc - w//2, y, r, g, b, scale)

# ── Build image ──
pixels = bytearray(W * H * 3)
# Fill BG
for i in range(0, len(pixels), 3):
    pixels[i:i+3] = BG

# Subtle center glow (cheap: just a few radial bands)
for band in range(5, 0, -1):
    cr = int(band * 8)
    alpha = 0.08 * (6 - band)
    draw_fill_circle(pixels, W//2, H//2, cr, 201, 168, 76, alpha)

# Thin border
B = 12
BR = (201, 168, 76)
draw_rect(pixels, 0, 0, W, B, *BR, 0.4)          # top
draw_rect(pixels, 0, H-B, W, B, *BR, 0.4)         # bottom
draw_rect(pixels, 0, 0, B, H, *BR, 0.4)            # left
draw_rect(pixels, W-B, 0, B, H, *BR, 0.4)         # right

# Corner dots
for cx2, cy2 in [(B+5, B+5), (W-B-6, B+5), (B+5, H-B-6), (W-B-6, H-B-6)]:
    draw_fill_circle(pixels, cx2, cy2, 4, *BR, 0.6)

# ── Title text (bottom 160px) ──
TXT_Y = H // 2 - 30  # shift lower from center - actually let me put title in lower half
# Put title below center, centered horizontally
title_base_y = H // 2 + 40

# Actually: put big title text in the lower half
base = H - 120

draw_ctr(pix=pixels, s="THE TAROT", xc=W//2, y=base, r=240, g=235, b=220, scale=5)
draw_ctr(pix=pixels, s="CORRESPONDENCE CODEX", xc=W//2, y=base+45, r=201, g=168, b=76, scale=2)
draw_ctr(pix=pixels, s="GOLDEN DAWN HERMETIC QABALAH", xc=W//2, y=base+68, r=140, g=120, b=60, scale=1)
draw_ctr(pix=pixels, s="ALL 78 CARDS  ONE REFERENCE", xc=W//2, y=base+82, r=140, g=120, b=60, scale=1)

# Bottom tagline
draw_ctr(pixels, "THE STRUCTURAL LANGUAGE OF TAROT", W//2, H-25, 100, 90, 75, 1)

# Top info
draw_str(pixels, "DYRNE CIPHER", 35, 22, 100, 90, 75, 1)
draw_str(pixels, "V1.0", W - 55, 22, 100, 90, 75, 1)

# ── Stylized Tree of Life in upper portion ──
tcx, tcy = W//2, H // 2 - 80  # tree center
SCALE = 55  # scale factor for sephiroth spacing

# Sephiroth positions
sp = {
    'K':  (0,           -4.0 * SCALE + tcy),
    'Ch': (-1.5*SCALE + tcx, -2.8*SCALE + tcy),
    'Bi': (1.5*SCALE + tcx, -2.8*SCALE + tcy),
    'C':  (-1.5*SCALE + tcx, -1.2*SCALE + tcy),
    'G':  (1.5*SCALE + tcx, -1.2*SCALE + tcy),
    'T':  (0,            0.0*SCALE + tcy),
    'N':  (-1.5*SCALE + tcx,  1.5*SCALE + tcy),
    'H':  (1.5*SCALE + tcx,  1.5*SCALE + tcy),
    'Y':  (0,            2.8*SCALE + tcy),
    'M':  (0,            4.2*SCALE + tcy),
}

# Paths
paths = [
    ('K','Ch'),('K','Bi'),('K','T'),
    ('Ch','Bi'),('Ch','C'),('Ch','G'),
    ('Bi','C'),('Bi','G'),
    ('C','G'),('C','T'),('C','N'),
    ('G','T'),('G','H'),
    ('T','Y'),('T','N'),('T','H'),
    ('N','H'),('N','Y'),('N','M'),
    ('H','Y'),('H','M'),
    ('Y','M'),
]

# Draw paths (faint gold)
for a, b in paths:
    x0, y0 = sp[a]
    x1, y1 = sp[b]
    draw_line(pixels, x0, y0, x1, y1, 120, 100, 45, 0.35)

# Draw nodes
for name2, (nx2, ny2) in sp.items():
    draw_fill_circle(pixels, int(nx2), int(ny2), 5, 201, 168, 76, 0.7)

# ── Small Hebrew letters near nodes (optional — uses simple symbols) ──
# Skip for simplicity - the geometric form is enough

make_png(pixels)
print("Done!")
