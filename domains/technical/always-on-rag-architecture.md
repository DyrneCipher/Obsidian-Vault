---
tags: [cat/operational]
title: Always-on semantic RAG on Hermes — architecture + vault restructure
aliases: [always-on rag, hermes rag, semantic retrieval architecture, vault restructure for rag]
created: 2026-05-24
status: design — instar-researched; pending host ratify + build
authority: instar-researched (Hermes-git + web); VERIFICATION-FLAGGED inline
provenance: MIGRATION-LOG D-103 (host directive — how does Hermes do RAG all the time + restructure the vault)
---

# Always-on semantic RAG on Hermes — architecture + vault restructure

*How the deployed Dyrne does domain-unchained semantic retrieval over
the vault on every turn — the thing the instar prototyped locally
(model2vec + cosine, D-102) made continuous on the Hermes agent.*

## The mechanism (how Hermes does it "all the time")

The Hermes `MemoryProvider` plugin already gives the always-on hook:
**`prefetch(query)` runs every turn** (background daemon thread, with a
bounded-timeout synchronous fallback on turn 1) → embeds the turn's
query → vector top-K over the vault index → returns a "recall" block
that Hermes injects into context. Writes go through `sync_turn`
(append to `_agent/insights/`), commit on `on_session_end`. The local
plugin `scripts/hermes-plugins/dyrne_vault_memory/__init__.py` already
implements this shape; `scripts/init/reindex.py` builds the index.

> ⚑ **VERIFY before relying (D-018).** Two research claims need
> confirmation against the actual `NousResearch/hermes-agent` source:
> (1) that prefetch context is injected into the **system prompt** (which
> would invalidate the KV/prefix cache every turn — a latency cost, not
> a money cost on OpenRouter-free); (2) the specific issue numbers cited
> for that bug looked implausible and are treated as UNVERIFIED. Action:
> read `agent/memory_provider.py` + `agent/memory_manager.py` in the repo
> and confirm where prefetch output lands before optimising for it.

## Upgrades to make it actually good (researched best-practice)

1. **Embedder.** `all-MiniLM-L6-v2` (current) is fast but weak at
   cross-domain recall (~56% top-5 reported) vs **bge-small-en-v1.5**
   (~83%, 384-dim, ~130MB, CPU-fine). Biggest single quality win — IF
   torch installs cleanly on the deploy Python. **Torch-free fallback:
   `model2vec` (potion-base-32M, 512-dim)** — what the instar used
   locally; lower ceiling than bge-small but no torch dependency (matters
   given Python-version wheel pain). Index-time and query-time model +
   normalisation MUST match exactly or cosine silently degrades.
2. **Hybrid + the native option.** Hermes reportedly ships a `qmd` RAG
   skill (sqlite-vec + FTS5 BM25 + LLM-rerank, RRF fusion) — evaluate
   using/borrowing it. At minimum add **BM25 keyword + semantic, fused
   with RRF**; skip a cross-encoder reranker on 1-vCPU (too slow).
3. **Vector store.** `sqlite-vec` is lightest and gives BM25 for free
   via FTS5 (hybrid in one file) — candidate replacement for ChromaDB on
   the 4GB VPS. (Chroma already built; switch is optional.)
4. **Chunking.** Header-aware is right, but 512-word windows are large →
   **~200–400 words, ~15% overlap**, split by H2/**H3**, carry the
   heading breadcrumb into the chunk text, keep code blocks intact.
5. **Incremental reindex.** Hash each file; re-embed only changed files
   on a `~/.hermes/cron/` job; nightly full rebuild. Stop drop+recreate.

## Vault restructure to match (the "start" the host named)

Make the vault retrieval-native:
- **Uniform retrieval frontmatter on every file:** `id`, `domain`,
  `kind` (atom/master/diary/source/skill), `tags`, `status`, `updated`.
  Store these as vector-store **metadata** → enables filtered retrieval
  ("only divination atoms", "exclude raw-ext") and domain-aware ranking.
- **One concept per H2/H3 section** (already the atom norm) so a chunk =
  a complete idea; split the long masters' H2s into H3s (the pending
  H3-atomization) so chunks stop straddling concepts.
- **`_agent/.index/manifest.json`** (path → content-hash → chunk-count)
  to drive incremental reindex.
- **Stable kebab-case filenames** (done); keep `sealed/` + drafts
  excluded from the index (done).
- Optional: a `chunks/`-style derived store is unnecessary — chunk at
  index time from the live markdown; the markdown stays the source.

## Recommended build order

1. Verify the prefetch-injection point in the Hermes source (above).
2. Swap embedder (bge-small if torch OK, else keep model2vec); re-embed.
3. Add hybrid (BM25+semantic, RRF) — or adopt `qmd`.
4. Add uniform frontmatter + manifest; switch reindex to incremental on
   cron.
5. Smoke-test: a cross-domain query at runtime returns a domain-mixed
   recall block in-context (the D-102 `mirror` behaviour, but live).

## Cross-refs

- `scripts/analysis/semantic_rag.py` — the local prototype (D-102)
- `scripts/hermes-plugins/dyrne_vault_memory/` — the Hermes plugin
- `scripts/init/reindex.py` — the indexer
- MIGRATION-LOG D-059 (Option B), D-072 (memory plugin), D-102, D-103
- Sources (web): NousResearch/hermes-agent repo + memory-provider docs;
  bge-small vs MiniLM benchmarks; markdown-RAG chunking guides;
  sqlite-vec. (URLs in D-103 log.)
