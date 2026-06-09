#!/usr/bin/env python3
"""
Pure-Python PDF Generator — Zero Dependencies
=============================================
Generates a clean, multi-page PDF from structured text content.
Works on any Python 3 install — no pip, no external libraries needed.

Use this when:
- pip is not available (no venv, no install rights)
- reportlab/fpdf2/pypdf are not installed
- pandoc/wkhtmltopdf not available
- You need a quick text PDF from a constrained environment

Usage:
    python3 pure-python-pdf-generator.py output.pdf "Title" input.md
    python3 pure-python-pdf-generator.py output.pdf input.md
    python3 pure-python-pdf-generator.py output.pdf  # stdin

Format for input markdown:
    ## Heading 1         -> Large bold heading (new page)
    ### Heading 2        -> Medium bold heading
    #### Heading 3       -> Small bold heading
    ---                 -> Horizontal rule
    | col | col |       -> Table row (simple pipe-delimited)
    Regular text         -> Body paragraphs (bold markers stripped)
"""

import os
import sys
import zlib

# Page dimensions (A4)
PW, PH = 595, 842
M = 50  # margin
BW = PW - 2 * M  # body width

# Font sizes
SZ = {"title": 28, "h1": 20, "h2": 15, "h3": 13, "body": 10, "small": 8}


def esc(s):
    """Escape string for PDF text objects."""
    r = []
    for ch in s:
        if ch in ('(', ')', '\\'):
            r.append('\\' + ch)
        elif ord(ch) < 32 or ord(ch) > 126:
            r.append(' ')
        else:
            r.append(ch)
    return ''.join(r)


def char_w(font_size):
    """Approximate average char width for Helvetica at given size."""
    return font_size * 0.53


def wrap_text(text, font_size, max_width):
    """Word-wrap text to fit within max_width points."""
    cpd = int(max_width / char_w(font_size))
    if cpd < 10:
        cpd = 10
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


class PDFDoc:
    """Build PDF as a sequence of page content streams."""

    def __init__(self):
        self.pages = []
        self.cur = bytearray()
        self.y = PH - M
        self._pagenum = 0

    def new_page(self):
        if self.cur:
            self.pages.append(self.cur)
        self.cur = bytearray()
        self.y = PH - M
        self._pagenum += 1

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
                "BT\n{fn} {size} Tf\n{colour} rg\n"
                "{x:.1f} {y:.1f} Td\n({text}) Tj\nET\n".format(
                    fn=fn, size=size, colour=colour,
                    x=x, y=self.y, text=esc(line)
                ).encode()
            )
            self.y -= leading

    def hr(self, colour="0.6 0.6 0.6"):
        self.need(10)
        y = self.y
        self.cur += (
            "0.4 w\n{colour} RG\n{M} {y:.1f} m\n{M2} {y:.1f} l\nS\n".format(
                colour=colour, M=M, y=y, M2=M+BW
            ).encode()
        )
        self.y -= 10

    def draw_table(self, rows, header=True, size=None):
        if size is None:
            size = SZ["small"]
        ncols = max(len(r) for r in rows)
        if ncols == 0:
            return
        cw = BW / ncols
        lh = size * 1.6
        for ri, row in enumerate(rows):
            while len(row) < ncols:
                row.append('')
            self.need(lh + 4)
            yb = self.y - lh
            x = M
            bold = header and ri == 0
            for cell in row[:ncols]:
                c = esc(cell[:35])
                fn = "/F2" if bold else "/F1"
                self.cur += (
                    "BT\n{fn} {size} Tf\n0 0 0 rg\n"
                    "{x:.1f} {yb:.1f} Td\n({c}) Tj\nET\n".format(
                        fn=fn, size=size, x=x, yb=yb, c=c
                    ).encode()
                )
                x += cw
            self.y = yb - 2
        self.y -= 6

    def finish(self):
        if self.cur:
            self.pages.append(self.cur)
        return self.pages


def render_markdown_to_pdf(md_text, title=None):
    """
    Render markdown string into page content streams.
    Supports: # headings, --- rules, pipe tables, **bold** stripped, paragraphs.
    """
    doc = PDFDoc()
    doc.new_page()
    lines = md_text.split('\n')

    if title:
        doc.gap(60)
        doc.text(title, SZ["title"] + 4, bold=True, colour="0.18 0.08 0.38")
        doc.gap(6)
        doc.hr("0.7 0.6 0.85")
        doc.gap(6)
        doc.new_page()

    in_table = False
    table_rows = []
    i = 0

    def flush_table():
        nonlocal in_table
        if table_rows:
            doc.need(40)
            doc.draw_table(table_rows, header=True)
            doc.gap(6)
        in_table = False
        table_rows[:] = []

    while i < len(lines):
        line = lines[i]
        s = line.strip()

        # Table rows
        if s.startswith('|') and s.endswith('|'):
            parts = [p.strip() for p in s.strip('|').split('|')]
            if all(all(c in '-: ' for c in p) for p in parts):
                i += 1
                continue
            table_rows.append(parts)
            in_table = True
            i += 1
            continue
        else:
            if in_table:
                flush_table()

        # Horizontal rule
        if s in ('---', '***'):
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
            colours = {1: "0.18 0.08 0.38", 2: "0.18 0.08 0.38",
                        3: "0.25 0.12 0.45", 4: "0.3 0.15 0.5"}
            sizes = {1: SZ["h1"] + 2, 2: SZ["h1"], 3: SZ["h2"], 4: SZ["h3"]}
            gaps_h = {1: 3, 2: 3, 3: 0, 4: 0}
            gaps_t = {1: 6, 2: 6, 3: 4, 4: 3}
            if level <= 2:
                doc.new_page()
                doc.gap(8)
                doc.text(text, sizes.get(level, SZ["h2"]), bold=True,
                         colour=colours.get(level, "0 0 0"))
                doc.gap(gaps_h.get(level, 3))
                doc.hr()
                doc.gap(gaps_t.get(level, 6))
            else:
                doc.need(20)
                doc.gap(4)
                doc.text(text, sizes.get(level, SZ["h3"]), bold=True,
                         colour=colours.get(level, "0 0 0"))
                doc.gap(gaps_t.get(level, 3))
            i += 1
            continue

        # Normal text
        text = s.replace('**', '')
        if text.startswith('|') or text.endswith('|'):
            text = text.replace('|', '  ')
        doc.text(text, SZ["body"], leading=SZ["body"] * 1.5)
        i += 1

    if in_table:
        flush_table()

    return doc.finish()


def write_pdf(filepath, pages):
    """Write page content streams to a valid PDF 1.4 file."""
    n = len(pages)

    F1, F2 = 3, 4  # Font slots (Helvetica, Helvetica-Bold)
    first_stream = 5
    first_page_obj = first_stream + n

    objects = {}
    objects[1] = b"<< /Type /Catalog /Pages 2 0 R >>"
    kids = " ".join("{} 0 R".format(first_page_obj + i) for i in range(n))
    objects[2] = "<< /Type /Pages /Kids [{}] /Count {} >>".format(kids, n).encode()
    objects[3] = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"
    objects[4] = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>"

    for i, pg in enumerate(pages):
        compressed = zlib.compress(b"q\n" + pg + b"\nQ\n")
        si = first_stream + i
        objects[si] = (
            "<< /Length {} /Filter /FlateDecode >>\nstream\n".format(len(compressed)).encode()
            + compressed + b"\nendstream"
        )

    for i in range(n):
        pi = first_page_obj + i
        si = first_stream + i
        objects[pi] = (
            "<< /Type /Page /Parent 2 0 R "
            "/Contents {} 0 R "
            "/MediaBox [0 0 {} {}] "
            "/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> >>"
        ).format(si, PW, PH).encode()

    with open(filepath, 'wb') as f:
        f.write(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = {}
        for obj_num in sorted(objects):
            offsets[obj_num] = f.tell()
            f.write("{} 0 obj\n".format(obj_num).encode())
            f.write(objects[obj_num])
            f.write(b"\nendobj\n\n")

        xref = f.tell()
        m = len(objects) + 1
        f.write("0 {}\n0000000000 65535 f \n".format(m).encode())
        for obj_num in sorted(objects):
            f.write("{} 00000 n \n".format("{:010d}".format(offsets[obj_num])).encode())

        f.write("trailer\n<< /Size {} /Root 1 0 R >>\n".format(m).encode())
        f.write("startxref\n{}\n%%EOF\n".format(xref).encode())

    return os.path.getsize(filepath)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 pure-python-pdf-generator.py output.pdf [title] [input.md]")
        sys.exit(1)

    output_path = sys.argv[1]
    title = None
    input_path = None

    if len(sys.argv) >= 3:
        if sys.argv[2].endswith('.md'):
            input_path = sys.argv[2]
        else:
            title = sys.argv[2]
            if len(sys.argv) >= 4:
                input_path = sys.argv[3]

    if input_path:
        with open(input_path, 'r') as f:
            md_text = f.read()
    else:
        md_text = sys.stdin.read()

    pages = render_markdown_to_pdf(md_text, title=title)
    size = write_pdf(output_path, pages)
    print("PDF written: {}".format(output_path))
    print("Pages: {}, Size: {:,} bytes ({:.1f} KB)".format(len(pages), size, size / 1024))


if __name__ == '__main__':
    main()
