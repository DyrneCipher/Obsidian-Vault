#!/usr/bin/env python3
"""
Generate a styled PDF from the Tarot Correspondence Codex.
Pure Python 3 — no external dependencies. PDF 1.4 compliant.
"""

import os
import re
import zlib

INPUT_MD = "/opt/data/Documents/Obsidian Vault/_agent/workings/GUMROAD-CORRESPONDENCE-CODEX.md"
OUTPUT = "/opt/data/Documents/Obsidian Vault/_agent/workings/TAROT-CORRESPONDENCE-CODEX.pdf"

# Page dimensions (A4 in points)
PW, PH = 595.28, 841.89
ML, MR, MT, MB = 45, 45, 50, 50
TW = PW - ML - MR  # text width

# Colors (RGB 0-1)
GOLD = (0.79, 0.66, 0.30)
DARK = (0.13, 0.11, 0.09)
GRAY = 0.45
LIGHT_GRAY = (0.93, 0.93, 0.93)

# Font sizes
FS_BODY = 9
FS_TITLE = 18
FS_H1 = 14
FS_H2 = 11
FS_TABLE = 8
FS_TINY = 7

LH_BODY = 13
LH_TITLE = 22
LH_H1 = 18
LH_H2 = 14
LH_TABLE = 13


def tw(text, fs):
    """Approximate text width in points."""
    return len(text) * fs * 0.55


def wrap(text, fs, max_w):
    """Word-wrap text to fit max_w points."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = f"{cur} {w}".strip()
        if tw(test, fs) > max_w and cur:
            lines.append(cur)
            cur = w
        else:
            cur = test
    if cur:
        lines.append(cur)
    return lines or [""]


def clean_md(text):
    """Remove markdown bold/italic markers."""
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    text = re.sub(r'\*(.+?)\*', r'\1', text)
    return text


class Stream:
    def __init__(self):
        self.ops = []

    def BT(self):
        self.ops.append("BT")

    def ET(self):
        self.ops.append("ET")

    def Tf(self, font, size):
        self.ops.append(f"/{font} {size} Tf")

    def Td(self, x, y):
        self.ops.append(f"{x:.2f} {y:.2f} Td")

    def Tstar(self):
        self.ops.append("T*")

    def Tj(self, text):
        s = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        self.ops.append(f"({s}) Tj")

    def rg(self, r, g, b):
        self.ops.append(f"{r:.2f} {g:.2f} {b:.2f} rg")

    def RG(self, r, g, b):
        self.ops.append(f"{r:.2f} {g:.2f} {b:.2f} RG")

    def g(self, v):
        self.ops.append(f"{v:.2f} g")

    def S(self):
        self.ops.append("S")

    def f(self):
        self.ops.append("f")

    def m(self, x, y):
        self.ops.append(f"{x:.2f} {y:.2f} m")

    def l(self, x, y):
        self.ops.append(f"{x:.2f} {y:.2f} l")

    def re(self, x, y, w, h):
        self.ops.append(f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re")

    def TL(self, v):
        self.ops.append(f"{v:.2f} TL")

    def get(self):
        return "\n".join(self.ops)


def build():
    with open(INPUT_MD, "r") as f:
        lines = f.read().split("\n")

    # ── Parse markdown into elements ──
    elements = []
    i = 0
    in_table = False
    table_rows = []

    while i < len(lines):
        line = lines[i]

        # Table rows
        if line.startswith("|") and line.endswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            # Skip separator rows
            if all(re.match(r'^[-: ]+$', c) for c in cells if c):
                i += 1
                continue
            cells = [c for c in cells if c]
            if cells:
                if not in_table:
                    in_table = True
                    table_rows = []
                table_rows.append(cells)
            i += 1
            continue
        else:
            if in_table:
                elements.append(("table", table_rows))
                table_rows = []
                in_table = False

        if line.startswith("# "):
            elements.append(("title", line[2:].strip()))
        elif line.startswith("## "):
            elements.append(("h1", line[3:].strip()))
        elif line.startswith("### "):
            elements.append(("h2", line[4:].strip()))
        elif line.startswith("#### "):
            elements.append(("h3", line[5:].strip()))
        elif line.strip() == "---":
            elements.append(("hr",))
        elif line.startswith(">"):
            elements.append(("quote", line.lstrip("> ").strip()))
        elif re.match(r'^[-*] ', line):
            elements.append(("bullet", re.sub(r'^[-*] ', '', line).strip()))
        elif re.match(r'^\d+\. ', line):
            elements.append(("num", re.sub(r'^\d+\. ', '', line).strip()))
        elif line.strip() == "":
            elements.append(("spacer", 4))
        else:
            # Collect paragraph lines
            para = [line.strip()]
            j = i + 1
            while j < len(lines) and lines[j].strip() and not lines[j].startswith(("#", "|", "---", ">", "- ", "*")) and not re.match(r'^\d+\. ', lines[j]):
                para.append(lines[j].strip())
                j += 1
            text = clean_md(" ".join(para))
            elements.append(("body", text))
            i = j
            continue

        i += 1

    if in_table:
        elements.append(("table", table_rows))

    # ── Layout into pages ──
    pages = []  # list of Stream content strings
    s = Stream()
    y = PH - MT
    pg = 0

    def new_page():
        nonlocal s, y, pg
        c = s.get()
        if c.strip():
            pages.append(c)
        s = Stream()
        pg += 1
        y = PH - MT

    def need(h):
        if y - h < MB:
            new_page()

    def draw_hr():
        nonlocal y
        need(10)
        s.RG(*GOLD)
        s.m(ML, y)
        s.l(PW - MR, y)
        s.S()
        y -= 8

    for elem in elements:
        t = elem[0]

        if t == "title":
            text = elem[1]
            need(LH_TITLE + 20)
            s.BT()
            s.Tf("F2", FS_TITLE)
            s.rg(*DARK)
            s.Td(ML, y - LH_TITLE)
            s.Tj(text)
            s.ET()
            y -= LH_TITLE + 8
            # Gold underline
            s.RG(*GOLD)
            s.m(ML, y + 3)
            s.l(ML + tw(text, FS_TITLE), y + 3)
            s.S()
            y -= 14

        elif t == "h1":
            text = elem[1]
            need(LH_H1 + 16)
            y -= 6
            s.BT()
            s.Tf("F2", FS_H1)
            s.rg(*DARK)
            s.Td(ML, y - LH_H1)
            s.Tj(text)
            s.ET()
            y -= LH_H1 + 6
            s.RG(*GOLD)
            s.m(ML, y + 2)
            s.l(ML + 30, y + 2)
            s.S()
            y -= 8

        elif t == "h2":
            text = elem[1]
            need(LH_H2 + 10)
            y -= 4
            s.BT()
            s.Tf("F2", FS_H2)
            s.rg(*DARK)
            s.Td(ML, y - LH_H2)
            s.Tj(text)
            s.ET()
            y -= LH_H2 + 6

        elif t == "h3":
            text = elem[1]
            need(16)
            # Gold left bar
            s.rg(*GOLD)
            s.re(ML, y - 12, 3, 14)
            s.f()
            s.BT()
            s.Tf("F2", FS_BODY + 1)
            s.rg(*DARK)
            s.Td(ML + 8, y - 11)
            s.Tj(text)
            s.ET()
            y -= 18

        elif t == "spacer":
            y -= elem[1]

        elif t == "hr":
            draw_hr()

        elif t == "quote":
            text = clean_md(elem[1])
            wl = wrap(text, FS_BODY, TW - 20)
            h = len(wl) * LH_BODY + 8
            need(h)
            s.rg(*GOLD)
            s.re(ML, y - h, 3, h)
            s.f()
            s.BT()
            s.Tf("F3", FS_BODY)
            s.rg(0.3, 0.3, 0.3)
            s.Td(ML + 12, y - LH_BODY)
            for li, l in enumerate(wl):
                if li > 0:
                    s.Tstar()
                s.Tj(l)
            s.ET()
            y -= h + 6

        elif t == "body":
            text = elem[1]
            wl = wrap(text, FS_BODY, TW)
            h = len(wl) * LH_BODY
            need(h)
            s.BT()
            s.Tf("F1", FS_BODY)
            s.rg(*DARK)
            s.Td(ML, y - LH_BODY)
            for li, l in enumerate(wl):
                if li > 0:
                    s.Tstar()
                s.Tj(l)
            s.ET()
            y -= h + 5

        elif t == "bullet":
            text = clean_md(elem[1])
            wl = wrap(text, FS_BODY, TW - 15)
            h = len(wl) * LH_BODY + 2
            need(h)
            # Gold dot (small filled circle approximation)
            s.rg(*GOLD)
            s.re(ML + 4, y - 5, 4, 4)
            s.f()
            s.BT()
            s.Tf("F1", FS_BODY)
            s.rg(*DARK)
            s.Td(ML + 15, y - LH_BODY)
            for li, l in enumerate(wl):
                if li > 0:
                    s.Tstar()
                s.Tj(l)
            s.ET()
            y -= h

        elif t == "num":
            text = clean_md(elem[1])
            wl = wrap(text, FS_BODY, TW - 20)
            h = len(wl) * LH_BODY + 2
            need(h)
            s.BT()
            s.Tf("F1", FS_BODY)
            s.rg(*DARK)
            s.Td(ML + 5, y - LH_BODY)
            s.Tj(f"{elem[1].split('.')[0]}. " if False else "")
            s.ET()
            s.BT()
            s.Tf("F1", FS_BODY)
            s.Td(ML + 20, y - LH_BODY)
            for li, l in enumerate(wl):
                if li > 0:
                    s.Tstar()
                s.Tj(l)
            s.ET()
            y -= h

        elif t == "table":
            rows = elem[1]
            if not rows:
                continue
            nc = max(len(r) for r in rows)
            cw = TW / nc
            h = len(rows) * LH_TABLE + 10
            need(h)

            for ri, row in enumerate(rows):
                ry = y - ri * LH_TABLE
                cells = (row + [""] * nc)[:nc]

                if ri == 0:
                    # Header: gold bg
                    s.rg(*GOLD)
                    s.re(ML, ry - LH_TABLE - 2, TW, LH_TABLE + 4)
                    s.f()
                    s.g(0.12)
                    font = "F2"
                else:
                    if ri % 2 == 0:
                        s.rg(*LIGHT_GRAY)
                        s.re(ML, ry - LH_TABLE - 2, TW, LH_TABLE + 4)
                        s.f()
                    font = "F1"
                    s.g(0.15)

                # Row text
                s.BT()
                s.Tf(font, FS_TABLE)
                for ci, cell in enumerate(cells):
                    cx = ML + ci * cw + 3
                    cy = ry - LH_TABLE + 2
                    s.BT()
                    s.Tf(font, FS_TABLE)
                    s.Td(cx, cy)
                    s.Tj(cell.strip())
                    s.ET()
                s.ET()

            # Grid lines
            total_h = len(rows) * LH_TABLE + 2
            s.g(0.75)
            # Top, bottom, left, right
            s.m(ML, y); s.l(ML + TW, y); s.S()
            s.m(ML, y - total_h); s.l(ML + TW, y - total_h); s.S()
            s.m(ML, y); s.l(ML, y - total_h); s.S()
            s.m(ML + TW, y); s.l(ML + TW, y - total_h); s.S()
            # Column dividers
            for ci in range(1, nc):
                cx = ML + ci * cw
                s.m(cx, y); s.l(cx, y - total_h); s.S()

            y -= total_h + 10

    # Save last page
    final = s.get()
    if final.strip():
        pages.append(final)

    if not pages:
        pages.append("BT /F1 12 Tf 250 420 Td (Empty) Tj ET")

    # ── Write PDF ──
    n_pages = len(pages)

    # Pre-allocate object numbers:
    # 1: catalog, 2: pages tree
    # 3+2*i: page i, 4+2*i: content i
    # Then 3 font objects

    obj_contents = [None]  # 1-indexed placeholder

    def alloc(n=1):
        base = len(obj_contents)
        for _ in range(n):
            obj_contents.append(None)
        return base

    # Reserve slots
    F1_NUM = alloc(2 + n_pages * 2 + 3)  # returns first font obj num
    # Actually let's just pre-allocate the right count
    total_objs = 2 + n_pages * 2 + 3
    obj_contents = [None] * (total_objs + 1)  # index 0 unused

    CAT_NUM = 1
    PAGES_NUM = 2

    page_nums = []
    content_nums = []
    for i in range(n_pages):
        page_nums.append(3 + i * 2)
        content_nums.append(4 + i * 2)

    F1_NUM = 3 + n_pages * 2      # Helvetica
    F2_NUM = F1_NUM + 1            # Helvetica-Bold
    F3_NUM = F1_NUM + 2            # Helvetica-Oblique

    # Catalog
    obj_contents[CAT_NUM] = (
        f"<< /Type /Catalog /Pages {PAGES_NUM} 0 R >>", False
    )

    # Pages tree
    kids = " ".join(f"{p} 0 R" for p in page_nums)
    obj_contents[PAGES_NUM] = (
        f"<< /Type /Pages /Count {n_pages} /Kids [ {kids} ] >>", False
    )

    font_res = (
        f"<< /Font << /F1 {F1_NUM} 0 R /F2 {F2_NUM} 0 R /F3 {F3_NUM} 0 R >> >>"
    )

    for i in range(n_pages):
        # Content stream
        content_bytes = pages[i].encode("latin-1", errors="replace")
        compressed = zlib.compress(content_bytes)
        stream_data = (
            f"<< /Length {len(compressed)} /Filter /FlateDecode >>\n"
            f"stream\n"
        ).encode("latin-1") + compressed + b"\nendstream"
        obj_contents[content_nums[i]] = (stream_data, True)

        # Page
        obj_contents[page_nums[i]] = (
            f"<< /Type /Page /Parent {PAGES_NUM} 0 R "
            f"/MediaBox [ 0 0 {PW} {PH} ] "
            f"/Contents {content_nums[i]} 0 R "
            f"/Resources {font_res} >>",
            False
        )

    # Fonts
    obj_contents[F1_NUM] = ("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>", False)
    obj_contents[F2_NUM] = ("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>", False)
    obj_contents[F3_NUM] = ("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Oblique >>", False)

    # Write file
    with open(OUTPUT, "wb") as f:
        f.write(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")

        xref = []
        for i in range(1, len(obj_contents)):
            content, is_binary = obj_contents[i]
            xref.append(f.tell())

            if is_binary:
                f.write(f"{i} 0 obj\n".encode("latin-1"))
                f.write(content)
                f.write(b"\nendobj\n")
            else:
                f.write(f"{i} 0 obj\n{content}\nendobj\n".encode("latin-1"))

        xref_off = f.tell()
        f.write(b"xref\n")
        f.write(f"0 {total_objs + 1}\n".encode("latin-1"))
        f.write(b"0000000000 65535 f \n")
        for off in xref:
            f.write(f"{off:010d} 00000 n \n".encode("latin-1"))

        f.write(f"trailer\n<< /Size {total_objs + 1} /Root 1 0 R >>\n".encode("latin-1"))
        f.write(f"startxref\n{xref_off}\n".encode("latin-1"))
        f.write(b"%%EOF\n")

    size = os.path.getsize(OUTPUT)
    print(f"PDF: {OUTPUT}")
    print(f"Pages: {n_pages}, Size: {size:,} bytes ({size/1024:.1f} KB)")
    return n_pages, size


if __name__ == "__main__":
    build()
