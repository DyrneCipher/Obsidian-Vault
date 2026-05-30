#!/usr/bin/env python3
"""
retrieve.py — semantic retrieval against the vector index.

Invoked by `scripts/hermes-hooks/user-prompt-submit.sh` on every
agent turn. Reads the prompt from stdin, embeds via the local
Ollama embedding endpoint, queries ChromaDB for top-K matches,
emits them as markdown-formatted context-injection sections.

Ratified per D-059. Failure mode: emit nothing + exit 0 (do NOT
block the turn). Failure to retrieve is recoverable; failure to
turn is not.

Usage:
    echo "$PROMPT" | retrieve.py [--k 5] [--index PATH]
                                 [--embedding-model nomic-embed-text-v1.5]
                                 [--ollama-host http://localhost:11434]

Outputs:
    Markdown-formatted top-K matches, each headed with source path
    and section, suitable for direct injection into the model's
    context window.
"""

from __future__ import annotations

import argparse
import logging
import os
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--k", type=int, default=5)
    p.add_argument("--index", default=os.environ.get(
        "DYRNE_VAULT_ROOT", "/opt/dyrne/vault") + "/_agent/.index/chroma")
    p.add_argument("--embedding-model",
                   default="nomic-embed-text-v1.5")
    p.add_argument("--ollama-host",
                   default=os.environ.get(
                       "OLLAMA_HOST", "http://localhost:11434"))
    p.add_argument("--verbose", "-v", action="count", default=0)
    return p.parse_args()


def embed(text: str, model: str, host: str) -> list[float]:
    import requests
    r = requests.post(
        f"{host}/api/embeddings",
        json={"model": model, "prompt": text},
        timeout=15,
    )
    r.raise_for_status()
    return r.json()["embedding"]


def main() -> int:
    args = parse_args()
    log_level = logging.WARNING - (10 * args.verbose)
    logging.basicConfig(level=log_level,
                        format="%(levelname)s %(message)s")
    log = logging.getLogger("retrieve")

    prompt = sys.stdin.read().strip()
    if not prompt:
        log.info("empty prompt; nothing to retrieve")
        return 0

    index_dir = Path(args.index)
    if not index_dir.is_dir():
        log.warning("index not present at %s; skipping", index_dir)
        return 0

    try:
        import chromadb
    except ImportError:
        log.warning("chromadb not installed; skipping retrieval")
        return 0

    try:
        client = chromadb.PersistentClient(path=str(index_dir))
        coll = client.get_collection("dyrne")
    except Exception as e:
        log.warning("chromadb client/collection error: %s", e)
        return 0

    try:
        emb = embed(prompt, args.embedding_model, args.ollama_host)
    except Exception as e:
        log.warning("embed failed: %s", e)
        return 0

    try:
        results = coll.query(
            query_embeddings=[emb],
            n_results=args.k,
            include=["documents", "metadatas", "distances"],
        )
    except Exception as e:
        log.warning("chromadb query failed: %s", e)
        return 0

    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]
    dists = results.get("distances", [[]])[0]

    if not docs:
        log.info("no matches")
        return 0

    for i, (doc, meta, dist) in enumerate(zip(docs, metas, dists), 1):
        source = meta.get("source", "?")
        section = meta.get("section", "?")
        score = 1.0 - float(dist)  # cosine: lower distance = closer
        print(f"### Match {i} — {source} § {section} "
              f"(similarity ≈ {score:.3f})")
        print()
        print(doc)
        print()

    return 0


if __name__ == "__main__":
    sys.exit(main())
