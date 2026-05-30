#!/usr/bin/env python3
"""
pdf-ingest.py — extract markdown from PDFs into `_agent/raw/pdf/`.

Phase 5F v1 add-on ratified D-059. Uses Marker if available (best
quality); falls back to pypdf if not.

Per D-057 axis 2 (Darwinian adaptation: deep-research is an
adaptation she develops): PDFs are sources she ingests during her
own research. The extracted markdown lands in `_agent/raw/pdf/` as
read-only-from-Hermes source material; her curated takeaways go in
`_agent/insights/` separately (Karpathy raw/+wiki/ discipline,
selectively borrowed).

Per GC-002: never modifies the source PDF; only writes derived
markdown.

Usage:
    pdf-ingest.py <source.pdf> [--out PATH] [--name NAME]
                  [--engine marker|pypdf]

Output:
    `_agent/raw/pdf/<name>/<name>.md` (extracted text)
    `_agent/raw/pdf/<name>/source.pdf` (copy of original)
    `_agent/raw/pdf/<name>/manifest.yaml` (provenance metadata)
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import logging
import os
import shutil
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("source", help="path to source PDF")
    p.add_argument("--out", default=os.environ.get(
        "DYRNE_VAULT_ROOT", "/opt/dyrne/vault") + "/_agent/raw/pdf")
    p.add_argument("--name", default="",
                   help="output subdirectory name (default: from filename)")
    p.add_argument("--engine", choices=["marker", "pypdf", "auto"],
                   default="auto")
    p.add_argument("--verbose", "-v", action="count", default=0)
    return p.parse_args()


def extract_with_pypdf(src: Path) -> str:
    """Fast, lower-quality fallback."""
    try:
        from pypdf import PdfReader
    except ImportError:
        raise RuntimeError("pypdf not installed; `pip install pypdf`")
    reader = PdfReader(str(src))
    pages = []
    for i, page in enumerate(reader.pages, 1):
        try:
            text = page.extract_text() or ""
        except Exception:
            text = ""
        pages.append(f"## Page {i}\n\n{text}\n")
    return "\n".join(pages)


def extract_with_marker(src: Path) -> str:
    """Marker — best quality but heavier. Optional dependency."""
    try:
        from marker.convert import convert_single_pdf
        from marker.models import load_all_models
    except ImportError:
        raise RuntimeError(
            "marker not installed; `pip install marker-pdf` "
            "(heavy install — ~3 GB models). Use --engine pypdf for "
            "the lighter fallback.")
    models = load_all_models()
    md, _, _ = convert_single_pdf(str(src), models)
    return md


def main() -> int:
    args = parse_args()
    log_level = logging.WARNING - (10 * args.verbose)
    logging.basicConfig(level=log_level,
                        format="%(levelname)s %(message)s")
    log = logging.getLogger("pdf-ingest")

    src = Path(args.source).resolve()
    if not src.is_file():
        log.error("source PDF not found: %s", src)
        return 1

    name = args.name or src.stem.lower().replace(" ", "-")
    out_dir = Path(args.out) / name
    out_dir.mkdir(parents=True, exist_ok=True)

    # Provenance hash + copy of original
    with src.open("rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    shutil.copy2(src, out_dir / "source.pdf")

    # Extract
    engine = args.engine
    if engine == "auto":
        try:
            md = extract_with_marker(src)
            engine_used = "marker"
        except RuntimeError:
            md = extract_with_pypdf(src)
            engine_used = "pypdf"
    elif engine == "marker":
        md = extract_with_marker(src)
        engine_used = "marker"
    else:
        md = extract_with_pypdf(src)
        engine_used = "pypdf"

    # Write markdown
    out_md = out_dir / f"{name}.md"
    header = (
        f"---\n"
        f"title: {src.stem}\n"
        f"kind: raw-source-pdf\n"
        f"audience: dyrne-self\n"
        f"ingested: {dt.datetime.now().isoformat()}\n"
        f"source-filename: {src.name}\n"
        f"source-sha256: {digest}\n"
        f"engine: {engine_used}\n"
        f"---\n\n"
    )
    out_md.write_text(header + md, encoding="utf-8")

    # Manifest
    manifest = out_dir / "manifest.yaml"
    manifest.write_text(
        f"source: {src.name}\n"
        f"sha256: {digest}\n"
        f"ingested: {dt.datetime.now().isoformat()}\n"
        f"engine: {engine_used}\n"
        f"md_path: {out_md.name}\n",
        encoding="utf-8")

    log.info("ingested: %s → %s (engine=%s)", src.name, out_md, engine_used)
    print(f"OK  {out_md}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
