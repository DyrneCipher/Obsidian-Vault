#!/usr/bin/env python3
"""
Generate a PNG image using only Python stdlib (struct + zlib).
No PIL, no Pillow, no external dependencies.

Usage: import and call functions, or use as a library within a larger script.

Designed for Hermes VPS environments where pip is not available
and no image libraries are installed.

Functions:
    create_pixels(w, h, r=0, g=0, b=0)
    set_pixel(pix, w, h, x, y, r, g, b)
    blend_pixel(pix, w, h, x, y, r, g, b, a)  -- alpha 0.0-1.0
    fill_rect(pix, w, h, rx, ry, rw, rh, r, g, b, a=1.0)
    draw_hline(pix, w, h, y, x1, x2, r, g, b, a=1.0)
    draw_vline(pix, w, h, x, y1, y2, r, g, b, a=1.0)
    draw_line(pix, w, h, x0, y0, x1, y1, r, g, b, a=0.5)  -- Bresenham
    fill_circle(pix, w, h, cx, cy, rad, r, g, b, a=0.6)
    draw_char_5x7(pix, w, h, ch, x, y, r, g, b, scale=1)  -- returns char width
    draw_string_5x7(pix, w, h, s, x, y, r, g, b, scale=1)  -- returns total width
    draw_string_centered_5x7(pix, w, h, s, xc, y, r, g, b=1)
    save_png(pix, w, h, output_path)

Example cover-image script:
    pix = create_pixels(1200, 800)
    fill_rect(pix, 1200, 800, 0, 0, 1200, 800, 26, 20, 16)
    fill_circle(pix, 1200, 800, 600, 400, 5, 201, 168, 76, 0.7)
    draw_string_centered_5x7(pix, 1200, 800, "TITLE HERE", 600, 750, 240, 235, 220, 4)
    draw_hline(pix, 1200, 800, 50, 45, 1155, 201, 168, 76, 0.4)
    save_png(pix, 1200, 800, "output.png")
"""

import struct
import zlib


def create_pixels(w, h, r=0, g=0, b=0):
    """Create a w*h pixel buffer filled with a solid RGB color."""
    return bytearray([r, g, b] * (w * h))


def set_pixel(pix, w, h, x, y, r, g, b):
    if 0 <= x < w and 0 <= y < h:
        i = (y * w + x) * 3
        pix[i], pix[i+1], pix[i+2] = r, g, b


def blend_pixel(pix, w, h, x, y, r, g, b, a):
    if 0 <= x < w and 0 <= y < h:
        i = (y * w + x) * 3
        pix[i]   = int(pix[i]   * (1-a) + r * a)
        pix[i+1] = int(pix[i+1] * (1-a) + g * a)
        pix[i+2] = int(pix[i+2] * (1-a) + b * a)


def fill_rect(pix, w, h, rx, ry, rw, rh, r, g, b, a=1.0):
    for dy in range(max(0, -ry), min(rh, h - ry)):
        for dx in range(max(0, -rx), min(rw, w - rx)):
            if a >= 1.0:
                set_pixel(pix, w, h, rx+dx, ry+dy, r, g, b)
            else:
                blend_pixel(pix, w, h, rx+dx, ry+dy, r, g, b, a)


def draw_hline(pix, w, h, y, x1, x2, r, g, b, a=1.0):
    for x in range(max(0, min(x1,x2)), min(w, max(x1,x2)+1)):
        if a >= 1.0:
            set_pixel(pix, w, h, x, y, r, g, b)
        else:
            blend_pixel(pix, w, h, x, y, r, g, b, a)


def draw_vline(pix, w, h, x, y1, y2, r, g, b, a=1.0):
    for y in range(max(0, min(y1,y2)), min(h, max(y1,y2)+1)):
        if a >= 1.0:
            set_pixel(pix, w, h, x, y, r, g, b)
        else:
            blend_pixel(pix, w, h, x, y, r, g, b, a)


def draw_line(pix, w, h, x0, y0, x1, y1, r, g, b, a=0.5):
    N = max(abs(int(x1-x0)), abs(int(y1-y0)), 1)
    for i in range(N+1):
        t = i / N
        blend_pixel(pix, w, h, int(x0+(x1-x0)*t), int(y0+(y1-y0)*t), r, g, b, a)


def fill_circle(pix, w, h, cx, cy, rad, r, g, b, a=0.6):
    for dy in range(-rad, rad+1):
        for dx in range(-rad, rad+1):
            if dx*dx + dy*dy <= rad*rad:
                blend_pixel(pix, w, h, cx+dx, cy+dy, r, g, b, a)


# ── 5x7 pixel font (uppercase only) ──
_FONT_5X7 = {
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


def draw_char_5x7(pix, w, h, ch, x, y, r, g, b, scale=1):
    glyph = _FONT_5X7.get(ch.upper())
    if not glyph:
        return 5 * scale + 1
    for row in range(5):
        bits = glyph[row]
        for col in range(5):
            if bits & (1 << (4 - col)):
                fill_rect(pix, w, h, x + col*scale, y + row*scale, scale, scale, r, g, b)
    return 5 * scale + 1


def draw_string_5x7(pix, w, h, s, x, y, r, g, b, scale=1):
    cx = x
    for ch in s:
        cx += draw_char_5x7(pix, w, h, ch, cx, y, r, g, b, scale)
    return cx - x


def draw_string_centered_5x7(pix, w, h, s, xc, y, r, g, b, scale=1):
    total_w = sum(5 * scale + 1 for c in s)
    draw_string_5x7(pix, w, h, s, xc - total_w // 2, y, r, g, b, scale)
    return total_w


def save_png(pix, w, h, output_path):
    def chunk(ct, data):
        c = ct + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)

    raw = bytearray()
    for y in range(h):
        raw.append(0)
        rs = y * w * 3
        raw.extend(pix[rs:rs + w * 3])

    compressed = zlib.compress(raw)

    with open(output_path, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n')
        f.write(chunk(b'IHDR', struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)))
        f.write(chunk(b'IDAT', compressed))
        f.write(chunk(b'IEND', b''))

    import os
    sz = os.path.getsize(output_path)
    print(f"PNG saved: {output_path} ({sz//1024} KB, {w}x{h})")
