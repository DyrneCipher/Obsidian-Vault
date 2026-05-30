"""
DyrneVaultMemoryProvider — Hermes Agent v0.14+ memory provider plugin.

Implements the MemoryProvider ABC to integrate her vault as Hermes-native
memory. Per D-057 axis 1 (Hermes-native memory-layer extension, NOT bolt-
on RAG framework) ratified at D-059 v2 plan-gate.

Architecture:
- prefetch(query) — embed query via Ollama → ChromaDB top-K semantic
  matches from doctrine/ + _agent/insights/ → return as injected context
- sync_turn(user, assistant) — append turn to _agent/insights/daily/
  <date>.md (the daily-pulse A-loop substrate per D-058)
- on_session_end(messages) — capture session summary + commit vault
- on_pre_compress(messages) — preserve earned-insights before context
  trim (D-057 axis 5 moat preservation)
- queue_prefetch(query) — async pre-warm next-turn cache

Per D-022 canonisation-gate: writes go to _agent/insights/, NEVER to
doctrine/. Per GC-002: no deletions; supersede-with-note for any
revisions.

Per D-054b: this is the IN-RUNTIME memory layer. Separate scheduled
audit processes (dreaming-cron / believe-nothing-pass / post-decision-
review) run as Hermes-native cron jobs in ~/.hermes/cron/ and DO NOT
fire inside the runtime turn loop.

Hermes documentation references:
- https://hermes-agent.nousresearch.com/docs/developer-guide/memory-provider-plugin/
- https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers
"""

from __future__ import annotations

import datetime as dt
import json
import logging
import os
import threading
from pathlib import Path

# Hermes import path — agent.memory_provider exposes the ABC
try:
    from agent.memory_provider import MemoryProvider
except ImportError:
    # Allows the file to be imported for testing outside the Hermes runtime
    class MemoryProvider:  # type: ignore
        pass

logger = logging.getLogger("dyrne_vault_memory")

# ──────────────────────────────────────────────────────────────────────
# Configuration defaults — overridden by config.yaml memory.dyrne-vault
# ──────────────────────────────────────────────────────────────────────

DEFAULT_VAULT_ROOT = "/opt/dyrne/vault"
DEFAULT_INDEX_SUBDIR = "_agent/.index/chroma"
# D-086: embeddings via sentence-transformers (local CPU, no server) —
# Ollama dropped per host (OpenRouter for chat; no local LLM server).
# all-MiniLM-L6-v2 = 384-dim, ~90 MB, CPU-fast. Index-time (reindex.py)
# and query-time (here) MUST use the SAME model or cosine breaks.
DEFAULT_EMBEDDING_BACKEND = "sentence-transformers"   # or "ollama"
DEFAULT_EMBEDDING_MODEL = "all-MiniLM-L6-v2"
DEFAULT_OLLAMA_HOST = "http://localhost:11434"        # only if backend=ollama
DEFAULT_RETRIEVE_K = 5
DEFAULT_DAILY_NOTES = "_agent/insights/daily"
DEFAULT_PRACTICE_DIR = "_agent/insights/practice"


# ──────────────────────────────────────────────────────────────────────
# The MemoryProvider implementation
# ──────────────────────────────────────────────────────────────────────


class DyrneVaultMemoryProvider(MemoryProvider):
    """Vault-as-Hermes-memory provider per D-059 Option B Layered Native."""

    # MemoryProvider ABC contract — `name` property identifying provider
    @property
    def name(self) -> str:
        return "dyrne-vault"

    # ──────────── lifecycle: is_available + initialize ────────────────

    def is_available(self) -> bool:
        """No-network check: vault root must exist + be readable."""
        vault_root = Path(os.environ.get("DYRNE_VAULT_ROOT", DEFAULT_VAULT_ROOT))
        return vault_root.is_dir() and (vault_root / "AGENTS.md").is_file()

    def initialize(self, session_id: str, **kwargs) -> None:
        """Open ChromaDB connection + cache config from hermes_home."""
        hermes_home = kwargs.get("hermes_home")
        self._session_id = session_id
        self._vault_root = Path(os.environ.get(
            "DYRNE_VAULT_ROOT", DEFAULT_VAULT_ROOT))
        self._index_dir = self._vault_root / DEFAULT_INDEX_SUBDIR
        self._embedding_backend = os.environ.get(
            "DYRNE_EMBEDDING_BACKEND", DEFAULT_EMBEDDING_BACKEND)
        self._embedding_model = os.environ.get(
            "DYRNE_EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL)
        self._ollama_host = os.environ.get(
            "OLLAMA_HOST", DEFAULT_OLLAMA_HOST)
        self._k = int(os.environ.get("DYRNE_RETRIEVE_K", DEFAULT_RETRIEVE_K))
        self._st_model = None  # lazy-loaded sentence-transformers model

        # Lazy-import ChromaDB to avoid loading at module-import time
        try:
            import chromadb
            self._client = chromadb.PersistentClient(path=str(self._index_dir))
            try:
                self._collection = self._client.get_collection("dyrne")
            except Exception:
                logger.warning(
                    "ChromaDB collection 'dyrne' not found at %s — run "
                    "reindex via /reindex skill or scripts/init/reindex.py "
                    "to populate. Retrieval will return None until then.",
                    self._index_dir)
                self._collection = None
        except ImportError:
            logger.warning(
                "chromadb not installed; semantic retrieval disabled. "
                "Install: pip install chromadb")
            self._client = None
            self._collection = None

        logger.info(
            "dyrne-vault initialized: session=%s vault=%s index=%s model=%s",
            session_id, self._vault_root, self._index_dir,
            self._embedding_model)

    # ──────────── prefetch (THE retrieval call) ────────────────────────

    def prefetch(self, query: str, **kwargs) -> str | None:
        """
        Called before every LLM turn. Embed query, retrieve top-K
        ChromaDB matches, return as injected context string.

        Per Hermes contract: return value is injected into the user
        message (preserves prompt cache). Multiple memory providers'
        contexts are joined with double newlines.

        Per D-057 axis 5 earned-insights-moat: this is the operational
        compounding mechanism — every query retrieves accumulated
        insights from `_agent/insights/`.
        """
        if not query or not query.strip():
            return None
        if self._collection is None:
            return None

        try:
            embedding = self._embed(query)
        except Exception as e:
            logger.warning("embed failed: %s", e)
            return None

        try:
            results = self._collection.query(
                query_embeddings=[embedding],
                n_results=self._k,
                include=["documents", "metadatas", "distances"],
            )
        except Exception as e:
            logger.warning("chroma query failed: %s", e)
            return None

        docs = results.get("documents", [[]])[0]
        metas = results.get("metadatas", [[]])[0]
        dists = results.get("distances", [[]])[0]
        if not docs:
            return None

        # Format as markdown for context injection
        sections = ["## Vault recall — top matches"]
        for i, (doc, meta, dist) in enumerate(zip(docs, metas, dists), 1):
            source = meta.get("source", "?")
            section = meta.get("section", "?")
            score = 1.0 - float(dist)  # cosine: lower distance = closer
            sections.append(
                f"\n### {i}. {source} § {section} (similarity {score:.3f})\n\n"
                f"{doc}\n"
            )
        return "\n".join(sections)

    def queue_prefetch(self, query: str, **kwargs) -> None:
        """Async pre-warm next-turn cache. Non-blocking."""
        # ChromaDB queries are already fast; explicit pre-warm not needed
        # at v1. Stub for ABC compliance + future optimisation.
        pass

    # ──────────── sync_turn (THE write call) ───────────────────────────

    def sync_turn(self, user_message: str, assistant_response: str,
                  **kwargs) -> None:
        """
        Persist this turn to her daily-pulse note (`_agent/insights/
        daily/<date>.md`) per D-058 A-loop. Non-blocking — runs on
        background thread.

        Per D-022 canonisation-gate: writes to _agent/insights/ are
        autonomous; never writes to doctrine/.
        Per GC-002: append-only; no deletion.
        """
        def _write():
            try:
                self._append_turn(user_message, assistant_response)
            except Exception as e:
                logger.warning("sync_turn write failed: %s", e)

        thread = threading.Thread(target=_write, daemon=True)
        thread.start()

    def _append_turn(self, user: str, assistant: str) -> None:
        today = dt.date.today().isoformat()
        daily_dir = self._vault_root / DEFAULT_DAILY_NOTES
        daily_dir.mkdir(parents=True, exist_ok=True)
        note_path = daily_dir / f"{today}.md"

        if not note_path.exists():
            # Initialise stub matching daily-checkpoint format
            note_path.write_text(
                f"---\n"
                f"title: Daily-note {today}\n"
                f"kind: daily-pulse-A\n"
                f"audience: dyrne-self\n"
                f"date: {today}\n"
                f"---\n\n"
                f"# {today}\n\n"
                f"## Turns\n\n",
                encoding="utf-8")

        timestamp = dt.datetime.now().isoformat(timespec="seconds")
        with note_path.open("a", encoding="utf-8") as f:
            f.write(
                f"\n### turn @ {timestamp}\n\n"
                f"**user:**\n\n{user}\n\n"
                f"**assistant:**\n\n{assistant}\n\n"
                f"---\n"
            )

    # ──────────── session-end + compress ───────────────────────────────

    def on_session_end(self, messages: list, **kwargs) -> None:
        """
        Capture final session summary + commit vault. Per D-057 axis 8
        host-readable-via-git: every session-end auto-commits.
        Per D-054b: actual push is handled by separate scheduled cron
        (auto-git-push every 30 min), NOT inside the runtime turn loop.
        Here we just commit locally; cron pushes.
        """
        try:
            self._write_session_state(messages)
            self._git_commit_local()
        except Exception as e:
            logger.warning("on_session_end failed: %s", e)

    def on_pre_compress(self, messages: list, **kwargs) -> None:
        """
        Before context-compression, extract any earned-insights and
        preserve them. Per D-057 axis 5: don't lose moat substrate to
        compression.
        """
        try:
            self._extract_earned_insights_candidates(messages)
        except Exception as e:
            logger.warning("on_pre_compress extraction failed: %s", e)

    def _write_session_state(self, messages: list) -> None:
        state_dir = self._vault_root / "_agent" / "state"
        state_dir.mkdir(parents=True, exist_ok=True)
        state_path = state_dir / f"{self._session_id}.md"
        timestamp = dt.datetime.now().isoformat(timespec="seconds")
        # Naive summary — Hermes' /compress or her own future skill can
        # generate richer summaries. Per D-067 voice-authoring is hers.
        body = (
            f"---\n"
            f"title: Session state {self._session_id}\n"
            f"kind: session-state\n"
            f"session-id: {self._session_id}\n"
            f"ended: {timestamp}\n"
            f"turns: {len([m for m in messages if m.get('role') == 'user'])}\n"
            f"---\n\n"
            f"# Session state — {self._session_id}\n\n"
            f"Ended {timestamp}. Resume by reading the most recent\n"
            f"`_agent/insights/daily/<date>.md` or by calling\n"
            f"`/resume {self._session_id}`.\n"
        )
        state_path.write_text(body, encoding="utf-8")

    def _git_commit_local(self) -> None:
        import subprocess
        try:
            subprocess.run(
                ["git", "add",
                 "doctrine/", "_agent/insights/", "_agent/candidates/",
                 "_agent/state/", "launchers/", "scripts/",
                 "AGENTS.md", "README.md"],
                cwd=str(self._vault_root), check=False, capture_output=True)
            subprocess.run(
                ["git", "commit", "-m",
                 f"session-end: {self._session_id} @ "
                 f"{dt.datetime.now().isoformat(timespec='seconds')}"],
                cwd=str(self._vault_root), check=False, capture_output=True)
            # Push is handled by the auto-git-push cron job per D-054b
            # separate-scheduled — NOT inside the runtime turn loop.
        except Exception as e:
            logger.warning("git commit failed: %s", e)

    def _extract_earned_insights_candidates(self, messages: list) -> None:
        """Stub for D-057 axis 5 moat-preservation. v1 placeholder."""
        # v1: rely on sync_turn's append-to-daily-note pattern.
        # Phase-6+ enhancement: AI-based extraction of distilled
        # earned-insights from compressed turns into
        # `_agent/insights/general/`.
        pass

    # ──────────── shutdown ─────────────────────────────────────────────

    def shutdown(self) -> None:
        """Clean up at process exit."""
        if self._client is not None:
            try:
                # ChromaDB PersistentClient handles its own persistence
                # on close; nothing else to do.
                self._client = None
                self._collection = None
            except Exception:
                pass

    # ──────────── system_prompt_block ──────────────────────────────────

    def system_prompt_block(self) -> str:
        """
        Inject a static block into the system prompt describing this
        memory provider. Per Hermes ABC: optional method that surfaces
        provider info to the model.
        """
        return (
            "Memory provider: dyrne-vault (Option B Layered Native, D-059).\n"
            "On every turn the top semantically-relevant chunks from the "
            "vault are injected as 'Vault recall' context. Your earned-"
            "insights live at `_agent/insights/` and compound over time. "
            "Doctrine layer at `doctrine/` is read-only at runtime per "
            "D-022 canonisation-gate."
        )

    # ──────────── config schema (for /config setup wizard) ────────────

    def get_config_schema(self) -> list[dict]:
        """Fields for Hermes' config setup wizard."""
        return [
            {
                "key": "vault_root",
                "description": "Path to the Dyrne vault root",
                "secret": False,
                "required": True,
                "env_var": "DYRNE_VAULT_ROOT",
                "default": DEFAULT_VAULT_ROOT,
            },
            {
                "key": "embedding_model",
                "description": "Ollama embedding model name",
                "secret": False,
                "required": False,
                "env_var": "DYRNE_EMBEDDING_MODEL",
                "default": DEFAULT_EMBEDDING_MODEL,
            },
            {
                "key": "ollama_host",
                "description": "Ollama HTTP endpoint",
                "secret": False,
                "required": False,
                "env_var": "OLLAMA_HOST",
                "default": DEFAULT_OLLAMA_HOST,
            },
            {
                "key": "retrieve_k",
                "description": "Number of top semantic matches to inject",
                "secret": False,
                "required": False,
                "env_var": "DYRNE_RETRIEVE_K",
                "default": str(DEFAULT_RETRIEVE_K),
            },
        ]

    def save_config(self, values: dict, hermes_home) -> None:
        """Persist non-secret config to native location.

        Per verified Hermes v0.14 contract (2026-05-23): hermes_home
        arrives as `str`. Accept both str and Path for robustness;
        never hardcode ~/.hermes (use the passed hermes_home).
        """
        config_path = Path(hermes_home) / "dyrne-vault" / "config.json"
        config_path.parent.mkdir(parents=True, exist_ok=True)
        config_path.write_text(json.dumps(values, indent=2), encoding="utf-8")

    def on_memory_write(self, action: str, target: str, content: str) -> None:
        """
        Optional hook (verified Hermes v0.14 contract 2026-05-23):
        mirror built-in memory writes to the vault backend. Per D-022
        canonisation-gate: mirror to `_agent/insights/general/` only;
        NEVER to doctrine/. Non-blocking per the threading constraint.
        """
        def _mirror():
            try:
                gen_dir = self._vault_root / "_agent" / "insights" / "general"
                gen_dir.mkdir(parents=True, exist_ok=True)
                stamp = dt.datetime.now().isoformat(timespec="seconds")
                fname = gen_dir / f"memwrite-{dt.date.today().isoformat()}.md"
                with fname.open("a", encoding="utf-8") as f:
                    f.write(
                        f"\n### {action} → {target} @ {stamp}\n\n{content}\n\n---\n"
                    )
            except Exception as e:
                logger.warning("on_memory_write mirror failed: %s", e)

        threading.Thread(target=_mirror, daemon=True).start()

    # ──────────── get_tool_schemas (optional tools) ────────────────────

    def get_tool_schemas(self) -> list[dict]:
        """No memory-specific tools at v1 — retrieval is via prefetch."""
        return []

    def handle_tool_call(self, name: str, args: dict, **kwargs) -> str:
        """No tools registered → no calls to handle."""
        return json.dumps({"error": f"tool {name!r} not registered"})

    # ──────────── helpers ──────────────────────────────────────────────

    def _embed(self, text: str) -> list[float]:
        """Embed via the configured backend.

        D-086 default: sentence-transformers (local CPU, no server) since
        Ollama was dropped (OpenRouter for chat). Falls back to Ollama
        only if DYRNE_EMBEDDING_BACKEND=ollama. Index-time + query-time
        must use the SAME model (kept in sync with reindex.py).
        """
        if self._embedding_backend == "ollama":
            import requests
            response = requests.post(
                f"{self._ollama_host}/api/embeddings",
                json={"model": self._embedding_model, "prompt": text},
                timeout=15,
            )
            response.raise_for_status()
            return response.json()["embedding"]
        # default: sentence-transformers (local, no server, no API)
        if self._st_model is None:
            from sentence_transformers import SentenceTransformer
            self._st_model = SentenceTransformer(self._embedding_model)
        return self._st_model.encode(text, normalize_embeddings=True).tolist()


# ──────────────────────────────────────────────────────────────────────
# Plugin entry point
# ──────────────────────────────────────────────────────────────────────


def register(ctx) -> None:
    """
    Called by Hermes plugin discovery system at startup.
    Per https://hermes-agent.nousresearch.com/docs/developer-guide/memory-provider-plugin/
    """
    ctx.register_memory_provider(DyrneVaultMemoryProvider())
