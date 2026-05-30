---
tags: [cat/clean, cat/external-source]
title: Prior deployment learnings — harvested from origin/main (D-084)
audience: the host + dyrne
classification: operational-reference
authored: 2026-05-23 (D-084 harvest)
source: origin/main (a prior Claude Code session's running Ubuntu deployment)
authority: B-SUBSTRATE (operational-evidence; PROVEN-on-VPS)
---

# Prior deployment learnings — harvested from origin/main

*Per D-084 harvest-and-consolidate. `origin/main` was a prior
Claude Code session's RUNNING Hermes deployment on the Hostinger
VPS (May 15 2026). It proves a deployment already worked — this
de-risks Phase 6 + answers open technical questions. These are
the load-bearing operational facts, verified-by-prior-run (but
re-verify at OUR deployment per D-018).*

## ★ The proven LLM recipe (answers C-008/D-013 model selection)

| Fact | Value |
|---|---|
| **Model** | **Llama 3.2 1B Instruct, Q4_K_M quantisation** |
| Model size | 771 MB on disk |
| Runtime memory | ~2.2 GB (fits the 4 GB / no-swap KVM1 — D-036) |
| Engine | **llama-cpp-python** (NOT Ollama) |
| Server | FastAPI + uvicorn on `http://localhost:8000` |
| API shape | OpenAI-compatible `/v1/chat/completions` |
| Speed | 25-40 tokens/sec |
| Latency | 0.5-2 s per response |
| Location | `/opt/data/llm-server/` (model.gguf + venv + llm-server-smart.py) |
| Status when archived | 🟢 live, healthy, tested, 800+ s uptime |

**Implication:** Llama 3.2 1B Q4_K_M is a PROVEN fit for the box.
The model-selection question (DEPLOY-RUNBOOK Step 5) is answered:
**Llama 3.2 1B Q4_K_M works.** It leaves ~1.6 GB headroom — tight
but functional alongside ChromaDB + the OS.

## ★ Engine reconciliation — llama-cpp-python vs Ollama

My DEPLOY-RUNBOOK assumed **Ollama**. The prior PROVEN path used
**llama-cpp-python + FastAPI**. Both expose OpenAI-compatible
endpoints, so Hermes can talk to either. Reconciliation:
- **Proven**: llama-cpp-python serving GGUF on :8000
- **My runbook**: Ollama on :11434
- **Decision (Phase-6)**: either works. Ollama is simpler to
  install + manages models; llama-cpp-python is proven-here +
  lighter. **Recommend Ollama for ease UNLESS** the box is too
  tight, in which case the proven llama-cpp-python recipe is the
  fallback. EITHER WAY the embedding model (nomic-embed-text)
  still needs serving — Ollama also covers that, which tilts
  toward Ollama (one tool for chat + embed).

## ★ The REAL Hermes config.yaml schema (MAJOR reconciliation)

The working `config.yaml` (harvested verbatim to
`prior-working-config.yaml.reference`, 429 lines) reveals the
ACTUAL Hermes v0.14 config schema. **My D-072 config.yaml
invented several keys that do NOT match.**

**Real top-level keys (verified from working deployment):**
```
model: {default, provider, name}      # NOT my "model.default: ollama/..."
providers: {}
fallback_providers: []
credential_pool_strategies: {}
toolsets: [hermes-cli]
agent:  terminal:  web:  browser:  checkpoints:
file_read_max_chars:  tool_output:  tool_loop_guardrails:
compression:  prompt_caching:  openrouter:  bedrock:
auxiliary:  display:  dashboard:  privacy:
tts:  stt:  voice:  human_delay:
context:  memory:  delegation:
goals:  skills:  curator:  honcho: {}
timezone:  slack:  discord:  whatsapp:  telegram:
api_server:  mattermost:
```

**The prior deployment's model default:** `claude-haiku-4-5`
(provider: anthropic) — i.e. they ran HYBRID: Hermes defaulting
to Claude Haiku + the self-hosted Llama 3.2 1B available on
:8000. This matches the D-036 hybrid intent (local-default +
sparing-API) BUT in the reverse default (API-default + local-
available).

**My D-072 config divergences (need fixing):**
- I invented `smart_model_routing:` — real schema uses
  `providers` + `fallback_providers` + `credential_pool_
  strategies`
- I invented `gateway:` — real schema has per-platform keys
  (`slack: discord: telegram: whatsapp: mattermost:`)
- I invented `kanban:` + `security.approval_required:` — not in
  the real top-level schema (approval likely under `agent:` or
  `terminal:`)
- `memory:` `skills:` `curator:` `delegation:` `context:`
  `auxiliary:` — these ARE real; my usage needs aligning to the
  real sub-shapes
- The auxiliary sub-shape is `{provider, model, base_url,
  api_key, timeout, extra_body}` (verified)

## ★ Other harvested operational artifacts (on origin/main)

- `soul.md` (207 KB) — a large soul document; reference-archive
  (compare against her D-044 + identity domain; likely a prior
  voice/identity draft superseded by the rebuilt domains/identity)
- `HERMES-OPERATIVE-SOUL.md` + `HERMES-OPERATIVE-BIRTH-
  CERTIFICATE.md` — the prior session's operative-identity docs
- `skills/` (754 files) — prior skills; audit Phase-6 for any
  worth harvesting into hermes-skills/
- `profiles/` (677 files) — prior profile system
- Composio integration (composio-env venv — DISCARDED; the
  integration approach is referenceable but the venv is cruft)

## Phase-6 reconciliation items (forward register)

1. ★ **HIGH — rebuild `scripts/hermes-config/config.yaml`
   against the REAL schema** (using `prior-working-config.yaml.
   reference` as the template). My D-072 config has invented
   keys that Hermes will ignore or reject.
2. **Decide engine**: Ollama (simpler, covers embed) vs proven
   llama-cpp-python (lighter, proven). Lean Ollama.
3. **Model**: Llama 3.2 1B Q4_K_M (proven) as the local default
   OR Claude-Haiku-default + Llama-fallback (the prior hybrid).
   the host + Dyrne call.
4. **Audit `skills/` (754) + `soul.md`** from origin/main for
   any unique value to harvest into the rebuilt vault.
5. **Verify the real approval-gate location** in the schema
   (where `terminal`/`write_file` approval lives) so the D-022
   pre_tool_call gate + config align.

## Cross-refs

- `prior-working-config.yaml.reference` — the verbatim 429-line
  working config (the schema source-of-truth)
- `../../DEPLOY-RUNBOOK.md` — Steps 2+5 update with these facts
- `../../domains/technical/master-technical.md` D-036 + D-072
- MIGRATION-LOG D-084 (this harvest)
- D-018 — re-verify all these at OUR deployment; prior-run is
  strong evidence but not a guarantee on a fresh box
