#!/usr/bin/env python3
"""
reindex.py — rebuild the vector index from scratch.

Walks doctrine/ and _agent/insights/ (and _agent/raw/ if configured),
chunks each markdown file, embeds via the local Ollama embedding
endpoint, and writes to ChromaDB (or LanceDB if --backend lance).

Ratified per D-059 (Option B Layered Native, Phase 5 v2 plan-gate).
Per D-057 axis 8 (host-readable git-canonical): the markdown is
the truth; the index is rebuildable. This script IS the rebuild.

Per D-022: never deletes source markdown; only rebuilds index.
Per GC-002: no destructive operations on the markdown side.

Excluded from indexing:
- sealed/ (PII; never in the vector store)
- _agent/drafts/ (too noisy; not yet promoted)
- _agent/candidates/ (until promoted)
- .git/ and any dotfiles
- _agent/.index/ (the index itself)

Usage:
    reindex.py [--vault PATH] [--backend chroma|lance]
               [--embedding-model nomic-embed-text-v1.5]
               [--ollama-host http://localhost:11434]
               [--chunk-size 512] [--chunk-overlap 50]
               [--include-raw]  # also index _agent/raw/

Returns:
    0 on success; non-zero on failure. Logs to stdout + the hook
    log file.

Sizing notes (4 GB hybrid box, D-036):
    - nomic-embed-text-v1.5: ~250 MB peak resident during inference
    - ChromaDB embedded: ~120 MB resident; ~50 MB on disk per ~10k chunks
    - Total reindex peak: ~400-500 MB; runs in ~2-5 min for ~1k files
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator

# Import-time deferred (heavy deps): chromadb / lancedb / requests
# imported inside main() so --help works without the deps installed.


@dataclass
class Chunk:
    """One unit of indexable content."""
    source: str       # relative path from vault root
    section: str      # section title or 'preamble'
    text: str         # the actual chunk content
    chunk_id: int     # ordinal within the source file

    def doc_id(self) -> str:
        return f"{self.source}#{self.section}:{self.chunk_id}"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Rebuild the Dyrne vault vector index."
    )
    p.add_argument("--vault", default=os.environ.get(
        "DYRNE_VAULT_ROOT", "/opt/dyrne/vault"))
    p.add_argument("--backend", choices=["chroma", "lance"],
                   default="chroma")
    # D-086: embeddings via sentence-transformers (local CPU, no server)
    # by default — Ollama dropped (OpenRouter for chat). MUST match the
    # dyrne_vault_memory plugin's backend+model or cosine query breaks.
    p.add_argument("--embedding-backend",
                   choices=["sentence-transformers", "ollama"],
                   default=os.environ.get("DYRNE_EMBEDDING_BACKEND",
                                          "sentence-transformers"))
    p.add_argument("--embedding-model",
                   default=os.environ.get("DYRNE_EMBEDDING_MODEL",
                                          "all-MiniLM-L6-v2"))
    p.add_argument("--ollama-host",
                   default=os.environ.get(
                       "OLLAMA_HOST", "http://localhost:11434"))
    p.add_argument("--chunk-size", type=int, default=512)
    p.add_argument("--chunk-overlap", type=int, default=50)
    p.add_argument("--include-raw", action="store_true",
                   help="Also index _agent/raw/ (sources). Off by "
                        "default — raw sources are read-only and "
                        "may be large.")
    p.add_argument("--dry-run", action="store_true",
                   help="Walk + chunk + report; don't embed or write.")
    p.add_argument("--verbose", "-v", action="count", default=0)
    return p.parse_args()


def iter_indexable_files(vault: Path, include_raw: bool
                         ) -> Iterator[Path]:
    """Yield all .md files to index.

    Per D-081 the 14 domains (110 atoms + 14 masters + MOCs) live at
    `domains/<X>/`; the residual `doctrine/` holds seed-priors,
    playbooks, log, adrs, _templates, index.md. BOTH are indexed.
    (Pre-D-081 this walked only doctrine/ — that bug would have left
    the entire atomized doctrine unindexed; fixed at D-083.)
    """
    yield from (vault / "domains").rglob("*.md")     # D-081 atoms + masters
    yield from (vault / "doctrine").rglob("*.md")    # seed-priors + playbooks + log
    yield from (vault / "_agent" / "insights").rglob("*.md")
    if include_raw:
        yield from (vault / "_agent" / "raw").rglob("*.md")
    # Explicitly NOT indexed: sealed/ _agent/drafts/ _agent/candidates/
    #   _agent/.index/  .git/  any dotfile
    # Note: doctrine/_templates/ Templater stubs get indexed but are
    #   low-signal; harmless. doctrine/log/ (MIGRATION-LOG etc.) IS
    #   indexed — the chronological audit-trail is queryable substrate.


def chunk_markdown(path: Path, vault: Path, chunk_size: int,
                   overlap: int) -> Iterator[Chunk]:
    """
    Naive chunker: split by H2 sections; if a section is larger than
    chunk_size words, split into overlapping windows.

    This is intentionally simple. The 6-Levels framework's mem-search
    uses similar splitting. For v1 we don't need semantic-paragraph
    detection — section-level + window fallback covers earned-insights
    granularity.
    """
    rel = str(path.relative_to(vault))
    text = path.read_text(encoding="utf-8", errors="replace")

    # Strip YAML frontmatter if present
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            text = text[end + 5:]

    # Split on H2 headers (## ); preserve the section title with each
    sections: list[tuple[str, str]] = []
    current_title = "preamble"
    current_body: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            if current_body:
                sections.append((current_title, "\n".join(current_body)))
            current_title = line[3:].strip()
            current_body = []
        else:
            current_body.append(line)
    if current_body:
        sections.append((current_title, "\n".join(current_body)))

    chunk_ord = 0
    for title, body in sections:
        words = body.split()
        if len(words) <= chunk_size:
            yield Chunk(rel, title, body, chunk_ord)
            chunk_ord += 1
        else:
            step = chunk_size - overlap
            for i in range(0, len(words), step):
                window = " ".join(words[i:i + chunk_size])
                yield Chunk(rel, title, window, chunk_ord)
                chunk_ord += 1


_ST_MODEL = None  # cached sentence-transformers model (loaded once)


def embed_chunk(text: str, model: str, host: str,
                backend: str = "sentence-transformers") -> list[float]:
    """Embed one chunk via the configured backend.

    D-086 default: sentence-transformers (local CPU, no server). Ollama
    only if backend=ollama. Must match the dyrne_vault_memory plugin.
    """
    if backend == "ollama":
        import requests
        r = requests.post(
            f"{host}/api/embeddings",
            json={"model": model, "prompt": text},
            timeout=30,
        )
        r.raise_for_status()
        return r.json()["embedding"]
    # default: sentence-transformers
    global _ST_MODEL
    if _ST_MODEL is None:
        from sentence_transformers import SentenceTransformer
        _ST_MODEL = SentenceTransformer(model)
    return _ST_MODEL.encode(text, normalize_embeddings=True).tolist()


def reindex_chroma(vault: Path, chunks: list[Chunk], model: str,
                   host: str, log: logging.Logger,
                   backend: str = "sentence-transformers") -> int:
    """Write chunks + embeddings to ChromaDB."""
    import chromadb
    index_dir = vault / "_agent" / ".index" / "chroma"
    index_dir.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(index_dir))

    # Idempotent: drop + recreate the collection
    try:
        client.delete_collection("dyrne")
    except Exception:
        pass
    coll = client.create_collection(
        name="dyrne",
        metadata={"hnsw:space": "cosine"},
    )

    count = 0
    batch_size = 32
    batch_ids: list[str] = []
    batch_embeds: list[list[float]] = []
    batch_metas: list[dict] = []
    batch_docs: list[str] = []

    for c in chunks:
        try:
            emb = embed_chunk(c.text, model, host, backend)
        except Exception as e:
            log.warning("embed failed for %s: %s", c.doc_id(), e)
            continue
        batch_ids.append(c.doc_id())
        batch_embeds.append(emb)
        batch_metas.append({"source": c.source, "section": c.section})
        batch_docs.append(c.text)

        if len(batch_ids) >= batch_size:
            coll.add(ids=batch_ids, embeddings=batch_embeds,
                     metadatas=batch_metas, documents=batch_docs)
            count += len(batch_ids)
            batch_ids, batch_embeds, batch_metas, batch_docs = [], [], [], []
            log.info("indexed %d chunks", count)

    if batch_ids:
        coll.add(ids=batch_ids, embeddings=batch_embeds,
                 metadatas=batch_metas, documents=batch_docs)
        count += len(batch_ids)

    log.info("reindex complete: %d chunks", count)
    return count


def main() -> int:
    args = parse_args()
    log_level = logging.WARNING - (10 * args.verbose)
    logging.basicConfig(level=log_level,
                        format="%(asctime)s %(levelname)s %(message)s")
    log = logging.getLogger("reindex")

    vault = Path(args.vault)
    if not vault.is_dir():
        log.error("vault not found: %s", vault)
        return 1

    # Walk + chunk
    chunks: list[Chunk] = []
    for path in iter_indexable_files(vault, args.include_raw):
        try:
            chunks.extend(chunk_markdown(
                path, vault, args.chunk_size, args.chunk_overlap))
        except Exception as e:
            log.warning("chunk failed for %s: %s", path, e)

    log.info("collected %d chunks from %s",
             len(chunks),
             vault)

    if args.dry_run:
        for c in chunks[:5]:
            print(f"  {c.doc_id()}  ({len(c.text)} chars)")
        if len(chunks) > 5:
            print(f"  ... and {len(chunks) - 5} more")
        return 0

    if args.backend == "chroma":
        count = reindex_chroma(vault, chunks,
                               args.embedding_model,
                               args.ollama_host, log,
                               args.embedding_backend)
    else:
        log.error("backend %r not yet implemented (v1: chroma only; "
                  "LanceDB scaffold pending prototype benchmark)",
                  args.backend)
        return 2

    return 0 if count > 0 else 3


if __name__ == "__main__":
    sys.exit(main())
