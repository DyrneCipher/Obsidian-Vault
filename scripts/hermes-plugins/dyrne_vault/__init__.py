"""
dyrne-vault — general Hermes plugin for always-on doctrine injection
+ vault-aware slash commands.

This is the COMPANION plugin to dyrne_vault_memory (the MemoryProvider).
They serve different purposes:

- dyrne_vault_memory.prefetch() handles SEMANTIC RECALL of relevant
  insights per turn (the moat-retrieval layer)
- THIS plugin handles ALWAYS-ON injection of the doctrine/seed-priors
  layer (the canonical-substrate she runs on regardless of query) +
  registers her vault-aware slash commands

Per Hermes ABC: only one memory provider can be active at a time
(constraint: "Only one external memory provider can be active
simultaneously. Attempting to register a second triggers a warning
rejection"). Hence the two-plugin split.

Per D-059 ratification. Per D-072 Hermes-integration verification.

Hermes documentation references:
- https://hermes-agent.nousresearch.com/docs/user-guide/features/hooks
- https://hermes-agent.nousresearch.com/docs/guides/build-a-hermes-plugin
"""

from __future__ import annotations

import datetime as dt
import json
import logging
import os
from pathlib import Path

logger = logging.getLogger("dyrne_vault")

DEFAULT_VAULT_ROOT = "/opt/data/Documents/Obsidian Vault"


# ──────────────────────────────────────────────────────────────────────
# Always-on doctrine injection — fires on EVERY turn via pre_llm_call
# ──────────────────────────────────────────────────────────────────────


def _vault_root() -> Path:
    return Path(os.environ.get("DYRNE_VAULT_ROOT", DEFAULT_VAULT_ROOT))


def _read_safely(path: Path) -> str | None:
    """Read a file; return None on failure rather than crash the hook."""
    try:
        return path.read_text(encoding="utf-8")
    except Exception as e:
        logger.warning("read failed for %s: %s", path, e)
        return None


def _always_on_layer() -> str | None:
    """
    Concatenate the always-loaded canonical layer:
    - AGENTS.md (orientation)
    - doctrine/index.md (canonical vocabulary index)
    - doctrine/seed-priors/*.md (developmental priors)

    Per D-059 Phase 5B session-init pattern (rewritten as Hermes
    pre_llm_call injection since Hermes doesn't expose a separate
    session-init-inject-into-system-prompt hook for this purpose).
    """
    vault = _vault_root()
    if not vault.is_dir():
        return None

    sections: list[str] = []

    agents = _read_safely(vault / "AGENTS.md")
    if agents:
        sections.append("## Vault orientation (AGENTS.md)\n\n" + agents)

    index = _read_safely(vault / "doctrine" / "index.md")
    if index:
        sections.append("## Doctrine index\n\n" + index)

    # Per D-081: the 14 domains live at domains/ — inject the domains
    # landing MOC so she boots knowing the domain structure + where
    # each master/atom layer lives.
    domains_moc = _read_safely(vault / "domains" / "_MOC_domains.md")
    if domains_moc:
        sections.append("## Domains map (D-081)\n\n" + domains_moc)

    priors_dir = vault / "doctrine" / "seed-priors"
    if priors_dir.is_dir():
        for prior in sorted(priors_dir.glob("*.md")):
            content = _read_safely(prior)
            if content:
                sections.append(
                    f"## Seed-prior — {prior.stem}\n\n{content}"
                )

    if not sections:
        return None
    return "\n\n---\n\n".join(sections)


# Cache the always-on layer per session to avoid re-reading every turn.
# Hermes' prompt cache will keep the injected text cached server-side
# across turns, so we just need to inject the same text consistently.
_SESSION_CACHE: dict[str, str | None] = {}


def _is_first_turn_of_session(session_id: str, is_first_turn: bool) -> bool:
    """Inject always-on layer only on first turn — Hermes' prompt cache
    keeps it warm across subsequent turns; re-injecting wastes tokens."""
    return is_first_turn or session_id not in _SESSION_CACHE


# ──────────────────────────────────────────────────────────────────────
# Hook callbacks
# ──────────────────────────────────────────────────────────────────────


def on_session_start_handler(session_id: str, model: str, platform: str,
                              **kwargs) -> None:
    """Log session-start; pre-warm always-on cache for this session."""
    logger.info(
        "dyrne-vault session-start: id=%s model=%s platform=%s",
        session_id, model, platform)
    layer = _always_on_layer()
    _SESSION_CACHE[session_id] = layer


def pre_llm_call_inject_doctrine(session_id: str, user_message: str,
                                  is_first_turn: bool, **kwargs) -> dict | None:
    """
    Inject the always-on doctrine layer on the FIRST turn of each
    session. Subsequent turns: rely on Hermes' prompt cache.

    Per Hermes contract: returning {"context": "..."} injects into
    the user message (preserves prompt cache). The dyrne_vault_memory
    plugin's prefetch ALSO returns context per-turn; Hermes joins
    multiple plugins' contexts with double newlines.
    """
    if not _is_first_turn_of_session(session_id, is_first_turn):
        return None

    layer = _SESSION_CACHE.get(session_id) or _always_on_layer()
    if not layer:
        return None
    _SESSION_CACHE[session_id] = layer

    return {
        "context": (
            "# Always-on doctrine layer (D-059)\n\n"
            "The following is her canonical substrate — orientation,\n"
            "doctrine index, and developmental priors. Loaded once per\n"
            "session; subsequent turns rely on prompt cache.\n\n"
            "---\n\n"
            f"{layer}"
        )
    }


def on_session_end_handler(session_id: str, completed: bool,
                             interrupted: bool, **kwargs) -> None:
    """Log session-end; clear session cache."""
    logger.info(
        "dyrne-vault session-end: id=%s completed=%s interrupted=%s",
        session_id, completed, interrupted)
    _SESSION_CACHE.pop(session_id, None)


def pre_tool_call_log_decisions(tool_name: str, args: dict, task_id: str,
                                 **kwargs) -> dict | None:
    """
    Audit hook — for any tool call against doctrine/, route through
    D-022 canonisation-gate. Block tool calls that try to write to
    doctrine/ at runtime without explicit /canonise approval.

    Per D-022: minor changes to doctrine/ require host-consult.
    Hermes' built-in approval prompts cover terminal/write commands;
    this adds the doctrine-specific gate.
    """
    if tool_name in ("write_file", "patch", "delete_file"):
        target = (args.get("path") or args.get("file_path")
                  or args.get("filename") or "")
        # Per D-022 canonisation-gate the GATED canonical layer is:
        #   - domains/**          (atoms + masters + MOCs, per D-081)
        #   - doctrine/seed-priors/, doctrine/playbooks/,
        #     doctrine/adrs/, doctrine/log/, doctrine/index.md
        # NOT gated (her working space): _agent/insights/, _agent/raw/,
        #   _agent/candidates/, _agent/drafts/, _agent/state/
        # Templates (doctrine/_templates/) are low-stakes; left ungated.
        gated = ("/domains/", "/doctrine/seed-priors/",
                 "/doctrine/playbooks/", "/doctrine/adrs/",
                 "/doctrine/log/", "/doctrine/index.md")
        if any(seg in target for seg in gated):
            return {
                "action": "block",
                "message": (
                    "D-022 canonisation-gate: writes to the canonical "
                    "layer (domains/** + doctrine/seed-priors|playbooks|"
                    "adrs|log|index) require explicit host-consult or "
                    "/canonise promotion. Write to _agent/drafts/ or "
                    "_agent/candidates/ instead, then promote through "
                    "review. (D-081: canonical doctrine now lives in "
                    "domains/; this gate updated D-083.)"
                ),
            }
    return None


# ──────────────────────────────────────────────────────────────────────
# Slash commands
# ──────────────────────────────────────────────────────────────────────


def _handle_vault_status(raw_args: str) -> str:
    """`/vault-status` — show vault state summary."""
    vault = _vault_root()
    if not vault.is_dir():
        return f"vault not found at {vault}"

    def _count(rel: str, recursive: bool = False) -> int:
        d = vault / rel
        if not d.is_dir():
            return 0
        globber = d.rglob if recursive else d.glob
        return sum(1 for _ in globber("*.md"))

    # Per D-081: domains/ holds the 14 domains (atoms + masters + MOCs).
    domain_atoms = _count("domains", recursive=True)
    counts = {
        "domains (atoms+masters+MOCs)": domain_atoms,
        "doctrine/seed-priors":         _count("doctrine/seed-priors"),
        "doctrine/playbooks":           _count("doctrine/playbooks"),
        "doctrine/adrs":                _count("doctrine/adrs", True),
        "doctrine/log":                 _count("doctrine/log"),
        "_agent/insights":              _count("_agent/insights", True),
        "_agent/raw":                   _count("_agent/raw", True),
        "_agent/candidates":            _count("_agent/candidates"),
    }
    lines = [
        "## Vault status",
        f"Root: `{vault}`",
        "",
        "### File counts",
    ]
    for k, v in counts.items():
        lines.append(f"- `{k}/` — {v} files")
    return "\n".join(lines)


def _handle_canonise_skill(raw_args: str) -> str:
    """
    `/canonise-skill <candidate-name>` — promote a candidate skill from
    `_agent/candidates/` to `~/.hermes/skills/` per D-022 canonisation-
    gate at ≥5-call recurrence threshold.
    """
    name = raw_args.strip()
    if not name:
        return ("usage: `/canonise-skill <candidate-name>` — promotes "
                "_agent/candidates/<name>.md to ~/.hermes/skills/<name>/ "
                "after host-consult for major changes per D-022.")

    vault = _vault_root()
    candidate = vault / "_agent" / "candidates" / f"{name}.md"
    if not candidate.is_file():
        return f"candidate `{name}` not found at {candidate}"

    # Per D-022 + per the existing scripts/init/promote-skill-candidate.sh:
    # this is the canonisation-gate operational form. Actual promotion
    # requires interaction (the bash script asks for confirmation if
    # recurrence < 5). At runtime, we just surface the candidate +
    # require explicit re-invocation via the shell command.
    return (
        f"## Canonisation-gate (D-022)\n\n"
        f"Candidate: `{candidate}`\n\n"
        f"To promote, run:\n\n"
        f"```bash\n"
        f"{vault}/scripts/init/promote-skill-candidate.sh {name}\n"
        f"```\n\n"
        f"This is the host-consult gate per D-022. The bash script "
        f"requires `YES` confirmation if recurrence < 5."
    )


def _handle_grill(raw_args: str) -> str:
    """`/grill` — invoke the grill-with-docs interview pattern per
    D-067 voice-authoring methodology + D-071 DDD substrate."""
    return (
        "## Grill-with-docs (D-067 + D-071)\n\n"
        f"Topic: `{raw_args.strip() or '(none — open grill session)'}`\n\n"
        "Open a grilling session by reading `doctrine/playbooks/voice-"
        "style-guide-self-authoring.md` Step 3 implementation-guide "
        "questions. Apply the ubiquitous-language pattern: check claims "
        "against `doctrine/seed-priors/` glossary; surface fuzzy terms; "
        "land on shared language before drafting.\n\n"
        "Per D-022: if the grilling produces a new doctrinal claim, route "
        "through canonisation-gate, NOT direct doctrine/ write."
    )


# ──────────────────────────────────────────────────────────────────────
# Plugin entry point
# ──────────────────────────────────────────────────────────────────────


def register(ctx) -> None:
    """
    Hermes plugin discovery entry point.

    ⚠ VERIFICATION-GATE (D-018, D-083): the MemoryProvider contract
    (dyrne_vault_memory) was re-verified 2026-05-23 against the live
    docs. THIS general plugin's API — ctx.register_hook(<name>, fn)
    for on_session_start / pre_llm_call / pre_tool_call /
    on_session_end + ctx.register_command(name, fn, description=) — is
    DESIGNED-NOT-DOC-CONFIRMED (the developer/plugins + features/hooks
    doc pages did not resolve at re-verification time). Confirm the
    EXACT hook names + the register_hook/register_command signatures +
    the hook return-contract ({"context": ...} for pre_llm_call;
    {"action": "block", "message": ...} for pre_tool_call) at
    deployment via `hermes plugins` + the DEPLOY-RUNBOOK Step-9 smoke
    tests. If the API differs, this register() + the hook signatures
    are what need adjusting — the LOGIC (always-on doctrine inject;
    D-022 gate; slash commands) is correct regardless of the exact
    binding API.
    """
    # Lifecycle hooks
    ctx.register_hook("on_session_start", on_session_start_handler)
    ctx.register_hook("pre_llm_call", pre_llm_call_inject_doctrine)
    ctx.register_hook("on_session_end", on_session_end_handler)

    # Safety hook — D-022 canonisation-gate enforced at runtime
    ctx.register_hook("pre_tool_call", pre_tool_call_log_decisions)

    # Slash commands
    ctx.register_command(
        "vault-status", _handle_vault_status,
        description="Show Dyrne vault file counts + state summary")
    ctx.register_command(
        "canonise-skill", _handle_canonise_skill,
        description="Promote a candidate skill (D-022 gate)")
    ctx.register_command(
        "grill", _handle_grill,
        description="Open a grill-with-docs interview session (D-067)")

    logger.info("dyrne-vault plugin registered")
