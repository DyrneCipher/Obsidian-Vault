#!/usr/bin/env python3
"""
PDF Generator — The Complete Tarot Correspondence Codex
Pure Python, no external dependencies. Generates a clean single-column PDF.

Usage: python3 generate-pdf.py
"""

import os
import zlib
from datetime import datetime

VAULT = "/opt/data/Documents/Obsidian Vault"
INPUT = os.path.join(VAULT, "_agent/workings/GUMROAD-CORRESPONDENCE-CODEX.md")
OUTPUT = os.path.join(VAULT, "_agent/workings/TAROT-CORRESPONDENCE-CODEX.pdf")

# Page: 595 x 842 (A4)
PW, PH = 595, 842
M = 50  # margin
BW = PW - 2 * M  # body width = 495

# Font sizes
SZ = {"title": 28, "h1": 20, "h2": 15, "h3": 13, "body": 10, "small": 8}


def esc(s):
    """Escape string for PDF text."""
    r = []
    for ch in s:
        if ch in ('(', ')', '\\'):
            r.append('\\' + ch)
        elif ord(ch) < 32 or ord(ch) > 126:
            r.append(' ')
        else:
            r.append(ch)
    return ''.join(r)


# ── Character width for Helvetica (approx at 10pt) ──
# Average char width ~ 5.5pt at 10pt size. Scale linearly.
def char_w(font_size):
    return font_size * 0.53


def wrap_text(text, font_size, max_width):
    """Word-wrap text to fit within max_width."""
    cpd = int(max_width / char_w(font_size))  # chars per line
    lines = []
    for raw in text.split('\n'):
        if not raw:
            lines.append('')
            continue
        while len(raw) > cpd:
            br = raw.rfind(' ', 0, cpd + 1)
            if br < 0:
                br = cpd
            lines.append(raw[:br])
            raw = raw[br:].lstrip()
        lines.append(raw)
    return lines


class Doc:
    """Build PDF pages as content streams."""

    def __init__(self):
        self.pages = []         # list of bytearray content streams
        self.cur = bytearray()  # current page stream
        self.y = PH - M
        self.total_pages = 0

    def new_page(self):
        if self.cur:
            self.pages.append(self.cur)
        self.cur = bytearray()
        self.y = PH - M
        self.total_pages += 1

    def need(self, pts):
        if self.y - pts < M:
            self.new_page()

    def gap(self, pts):
        self.y -= pts

    def text(self, txt, size, bold=False, colour="0 0 0", indent=0, leading=None):
        if leading is None:
            leading = size * 1.45
        max_w = BW - indent
        for line in wrap_text(txt, size, max_w):
            self.need(leading)
            x = M + indent
            fn = "/F2" if bold else "/F1"
            self.cur += (
                f"BT\n{fn} {size} Tf\n{colour} rg\n"
                f"{x:.1f} {self.y:.1f} Td\n"
                f"({esc(line)}) Tj\nET\n".encode()
            )
            self.y -= leading

    def hr(self, colour="0.6 0.6 0.6"):
        self.need(10)
        y = self.y
        self.cur += (
            f"0.4 w\n{colour} RG\n{M} {y:.1f} m\n{M+BW} {y:.1f} l\nS\n".encode()
        )
        self.y -= 10

    def draw_table(self, rows, header=True, size=None):
        """Draw rows as a simple table. rows = list of list-of-str."""
        if size is None:
            size = SZ["small"]
        ncols = max(len(r) for r in rows)
        cw = BW / ncols
        lh = size * 1.6
        for ri, row in enumerate(rows):
            while len(row) < ncols:
                row.append('')
            yb = self.y - lh
            if yb < M:
                self.new_page()
                yb = self.y - lh
            x = M
            bold = header and ri == 0
            for cell in row:
                c = esc(cell[:30])  # truncate long cells
                fn = "/F2" if bold else "/F1"
                self.cur += (
                    f"BT\n{fn} {size} Tf\n0 0 0 rg\n"
                    f"{x:.1f} {yb:.1f} Td\n({c}) Tj\nET\n".encode()
                )
                x += cw
            self.y = yb - 2
        self.y -= 4

    def finish(self):
        if self.cur:
            self.pages.append(self.cur)
        return self.pages


def build_codex_pdf():
    """Read the markdown codex and build the PDF."""
    with open(INPUT, 'r') as f:
        md = f.read()
    lines = md.split('\n')

    doc = Doc()
    doc.new_page()

    # ── TITLE PAGE ──
    doc.gap(60)
    doc.text("THE COMPLETE TAROT", SZ["title"] + 4, bold=True, colour="0.18 0.08 0.38")
    doc.gap(6)
    doc.text("CORRESPONDENCE CODEX", SZ["title"], bold=True, colour="0.18 0.08 0.38")
    doc.gap(10)
    doc.hr("0.7 0.6 0.85")
    doc.gap(12)
    doc.text("Golden Dawn Hermetic Qabalah — All 78 Cards", SZ["h3"], colour="0.35 0.3 0.45")
    doc.gap(5)
    doc.text("Hebrew Letters · Astrology · Tree of Life Paths · Elements", SZ["small"], colour="0.5 0.45 0.55")
    doc.gap(40)
    doc.text("Author: Dyrne", SZ["body"])
    doc.text("Version 1.0 — 2026-05-30", SZ["body"])
    doc.gap(25)
    doc.text("This correspondence table is the structural language of tarot — "
             "not interpretation, but the grammar through which interpretation "
             "becomes possible.", SZ["small"], colour="0.5 0.45 0.55")
    doc.gap(25)
    doc.text("55+ primary sources read from actual text.", SZ["small"], colour="0.5 0.45 0.55")

    doc.new_page()

    # ── TABLE OF CONTENTS ──
    doc.text("TABLE OF CONTENTS", SZ["h1"], bold=True, colour="0.18 0.08 0.38")
    doc.gap(4)
    doc.hr()
    doc.gap(8)

    toc = [
        ("PART ONE: The Major Arcana (Cards 0-21)", 0),
        ("  Three Mother Letters (Elements)", 1),
        ("  Seven Double Letters (Planets)", 1),
        ("  Twelve Simple Letters (Zodiac)", 1),
        ("PART TWO: Quick Reference Tables", 0),
        ("  Major Arcana One-Line Essence", 1),
        ("  Hebrew Letters at a Glance", 1),
        ("  Astrological Attributions", 1),
        ("Source & Methodology", 0),
    ]
    for name, indent in toc:
        doc.text(name, SZ["body"] if indent else SZ["body"] + 1, bold=(indent == 0),
                 indent=indent * 20)

    doc.new_page()

    # ── MAIN CONTENT ──
    in_table = False
    table_rows = []

    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()

        # Table detection
        if s.startswith('|') and s.endswith('|'):
            parts = [p.strip() for p in s.strip('|').split('|')]
            # Skip separator rows like |---|---|
            if all(all(c in '-: ' for c in p) for p in parts):
                i += 1
                continue
            table_rows.append(parts)
            in_table = True
            i += 1
            continue
        else:
            if in_table and table_rows:
                doc.need(40)
                doc.draw_table(table_rows, header=True)
                doc.gap(6)
                table_rows = []
            in_table = False

        # Horizontal rule
        if s == '---' or s == '***':
            doc.gap(4)
            doc.hr()
            doc.gap(6)
            i += 1
            continue

        # Empty line
        if not s:
            doc.gap(SZ["body"] * 0.5)
            i += 1
            continue

        # Headings
        if s.startswith('#'):
            level = 0
            for ch in s:
                if ch == '#':
                    level += 1
                else:
                    break
            text = s[level:].strip()
            if level == 1:
                doc.new_page()
                doc.text(text, SZ["h1"] + 2, bold=True, colour="0.18 0.08 0.38")
                doc.gap(3)
                doc.hr()
                doc.gap(6)
            elif level == 2:
                doc.need(30)
                doc.gap(8)
                doc.text(text, SZ["h1"], bold=True, colour="0.18 0.08 0.38")
                doc.gap(3)
                doc.hr()
                doc.gap(6)
            elif level == 3:
                doc.need(25)
                doc.gap(6)
                doc.text(text, SZ["h2"], bold=True, colour="0.25 0.12 0.45")
                doc.gap(4)
            elif level == 4:
                doc.need(20)
                doc.gap(4)
                doc.text(text, SZ["h3"], bold=True, colour="0.3 0.15 0.5")
                doc.gap(3)
            else:
                doc.need(15)
                doc.text(text, SZ["body"], bold=True)
                doc.gap(2)
            i += 1
            continue

        # Normal text — strip markdown bold markers
        text = s.replace('**', '')
        # Remove leftover table pipes
        if text.startswith('|') or text.endswith('|'):
            text = text.replace('|', '  ')

        doc.text(text, SZ["body"], leading=SZ["body"] * 1.5)
        i += 1

    # Flush remaining table
    if in_table and table_rows:
        doc.draw_table(table_rows, header=True)
        doc.gap(6)

    pages = doc.finish()

    # ── WRITE PDF ──
    n = len(pages)
    # Objects: 1=catalog, 2=pages, 3=F1, 4=F2,
    #          5..5+N-1 = streams, 5+N..5+2N-1 = page dicts
    first_stream = 5
    first_page = first_stream + n

    objects = {}

    objects[1] = b"<< /Type /Catalog /Pages 2 0 R >>"
    kids = " ".join(f"{first_page + i} 0 R" for i in range(n))
    objects[2] = f"<< /Type /Pages /Kids [{kids}] /Count {n} >>".encode()
    objects[3] = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"
    objects[4] = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>"

    for i, pg_stream in enumerate(pages):
        data = b"q\n" + pg_stream + b"\nQ\n"
        compressed = zlib.compress(data)
        si = first_stream + i
        objects[si] = (
            f"<< /Length {len(compressed)} /Filter /FlateDecode >>\nstream\n".encode()
            + compressed + b"\nendstream"
        )

    for i in range(n):
        pi = first_page + i
        si = first_stream + i
        objects[pi] = (
            f"<< /Type /Page /Parent 2 0 R "
            f"/Contents {si} 0 R "
            f"/MediaBox [0 0 {PW} {PH}] "
            f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> >>"
        ).encode()

    with open(OUTPUT, 'wb') as f:
        f.write(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = {}
        for obj_num in sorted(objects):
            offsets[obj_num] = f.tell()
            f.write(f"{obj_num} 0 obj\n".encode())
            f.write(objects[obj_num])
            f.write(b"\nendobj\n\n")

        xref = f.tell()
        f.write(b"xref\n")
        m = len(objects) + 1
        f.write(f"0 {m}\n".encode())
        f.write(b"0000000000 65535 f \n")
        for obj_num in sorted(objects):
            f.write(f"{offsets[obj_num]:010d} 00000 n \n".encode())

        f.write(f"trailer\n<< /Size {m} /Root 1 0 R >>\n".encode())
        f.write(b"startxref\n")
        f.write(f"{xref}\n".encode())
        f.write(b"%%EOF\n")

    size = os.path.getsize(OUTPUT)
    print(f"PDF generated: {OUTPUT}")
    print(f"Pages: {n}, Objects: {len(objects)}, Size: {size:,} bytes ({size/1024:.1f} KB)")
    return OUTPUT


if __name__ == '__main__':
    build_codex_pdf()
