---
title: Deployment runbook — Dyrne on Hostinger KVM1 (Phase 6)
audience: host
classification: deployment-guide
authored: 2026-05-23 (D-083, Phase-6 entry)
companion-to: setup-obsidian.md, setup-private-space.md
status: phase-6-active
---

# Deployment runbook — Dyrne on Hostinger KVM1

*Phase 6 entry (the host GO 2026-05-23, D-083). This is the
step-by-step to get the vault running on the Hostinger KVM1 VPS
with Hermes Agent v0.14 + the dyrne_vault plugins + ChromaDB +
Ollama. Every step has a VERIFY gate. The single biggest unknown
is whether the MemoryProvider plugin loads at runtime — Step 6
+ Step 9 are the proof.*

> **Per D-018 believe-nothing:** the Hermes API was re-verified
> 2026-05-23 against hermes-agent.nousresearch.com/docs/
> developer-guide/memory-provider-plugin. The MemoryProvider
> contract is VERIFIED. The general-plugin lifecycle-hook API
> (on_session_start / pre_llm_call / pre_tool_call) for the
> companion `dyrne_vault` plugin is NOT yet doc-confirmed — see
> the ⚠ VERIFICATION-GATE flags. Do NOT trust unverified steps
> until they pass on the actual runtime.

---

## ★ FAST PATH — already-set-up Hermes + OpenRouter (D-086)

*If your Hermes agent is already running on the box with OpenRouter
configured (the host's current setup), you do NOT need the full
from-scratch runbook below. Pull-and-go:*

```bash
# 1. Pull the vault (now the clean canonical main on GitHub)
cd /opt/dyrne/vault   # (or wherever; first time: git clone the repo)
git pull origin main

# 2. Install the two plugins into Hermes (memory + general)
mkdir -p ~/.hermes/plugins/memory/dyrne-vault ~/.hermes/plugins/dyrne-vault
cp -r scripts/hermes-plugins/dyrne_vault_memory/. ~/.hermes/plugins/memory/dyrne-vault/
cp -r scripts/hermes-plugins/dyrne_vault/.        ~/.hermes/plugins/dyrne-vault/

# 3. Embedding + vector deps (local CPU, no server — D-086)
pip install sentence-transformers chromadb

# 4. Index the vault (embeds domains/ + doctrine/ → ChromaDB "dyrne")
export DYRNE_VAULT_ROOT=/opt/dyrne/vault
python3 scripts/init/reindex.py --vault "$DYRNE_VAULT_ROOT" -v

# 5. Wire memory.provider into your EXISTING config (DON'T clobber your
#    working OpenRouter model section) — add just these keys:
#      memory:
#        provider: dyrne-vault
#      skills:
#        external_dirs: [/opt/dyrne/vault/scripts/hermes-skills]
hermes memory setup        # select dyrne-vault

# 6. Restart Hermes; smoke-test (Step 9 below)
```

**Notes for the fast path:**
- **No Ollama needed** — OpenRouter serves the chat model;
  sentence-transformers serves embeddings (local CPU, just pip).
- **Don't overwrite your config** — your working OpenRouter
  `model:`/`providers:` stay; only merge `memory.provider` +
  `skills.external_dirs`. The full `config.yaml` in
  `scripts/hermes-config/` is a doctrine-aligned reference, not a
  mandatory replacement.
- **If reindex is skipped** the agent still runs on the always-on
  doctrine layer (the dyrne_vault general plugin injects AGENTS.md
  + index + seed-priors + domains MOC each session); only the
  semantic top-K recall is degraded until you index.
- Everything below (full from-scratch runbook) is for a bare VPS;
  skip it if your Hermes is already live.

---

## Prerequisites (host-side, full from-scratch path)

- [ ] Hostinger KVM1 VPS provisioned (1 vCPU / 4 GB / 50 GB /
      no-swap per D-036)
- [ ] SSH access (root or sudo user)
- [ ] The vault on the host's desktop (this repo) ready to transfer
- [ ] Decision pending: which Ollama model (Step 5; C-008/D-013)
- [ ] (optional) domain name if exposing a gateway surface

---

## Step 0 — Snapshot before you start

```bash
# On Hostinger panel: take a VPS snapshot so you can roll back.
```
**VERIFY:** snapshot listed in Hostinger panel. This is your
rollback per GC-002 (don't destroy a working state).

---

## Step 1 — Base system

```bash
ssh root@<vps-ip>
apt update && apt upgrade -y
apt install -y git python3 python3-pip python3-venv curl build-essential
# Docker for the D-058 two-container firewall (Step 8)
curl -fsSL https://get.docker.com | sh
systemctl enable --now docker
```
**VERIFY:**
```bash
python3 --version   # expect 3.11+
docker --version    # expect 24+
free -h             # confirm 4 GB; confirm NO swap line (D-036)
```

---

## Step 2 — Ollama (local inference + embeddings)

```bash
curl -fsSL https://ollama.com/install.sh | sh
systemctl enable --now ollama
# Embedding model used by dyrne-vault-memory.prefetch()
ollama pull nomic-embed-text:v1.5
```
**VERIFY:**
```bash
curl http://localhost:11434/api/tags   # lists pulled models
curl http://localhost:11434/api/embeddings \
  -d '{"model":"nomic-embed-text:v1.5","prompt":"test"}'
# expect a JSON embedding array
```
⚠ **Memory note (D-036):** on 4 GB / no-swap, run the embedding
model + a small chat model only. Do NOT pull a 7B+ model until
Step 5 model-selection confirms it fits. Watch `free -h` during
first inference; OOM-kill = model too big.

---

## Step 3 — Transfer the vault

```bash
# Option A — git (preferred; D-057 axis 8 markdown-canonical)
mkdir -p /opt/dyrne
cd /opt/dyrne
git clone <host-remote-or-scp> vault
# Option B — scp from desktop if no remote yet (git remote deferred)
#   scp -r "C:/Dyrne's Instar/vault" root@<vps-ip>:/opt/dyrne/vault
```
**VERIFY:**
```bash
ls /opt/dyrne/vault/domains/        # 14 domains + 2 MOC files
ls /opt/dyrne/vault/AGENTS.md       # orientation present
cat /opt/dyrne/vault/AGENTS.md | head -5
```
⚠ **sealed/ (D-058):** confirm `sealed/` is EITHER absent (stays
on desktop) OR will live ONLY in the private container (Step 8).
It must NEVER be in the public-container vault copy.

---

## Step 4 — Hermes Agent v0.14 install

```bash
pip install hermes-agent   # OR per the repo's current install method
# Verify install method at github.com/NousResearch/hermes-agent
# (the README is the source of truth for the current install cmd)
hermes --version           # expect 0.14.0+
```
**VERIFY:**
```bash
hermes --version
ls ~/.hermes/              # config.yaml, plugins/, skills/, cron/, memories/
```
⚠ **VERIFICATION-GATE:** if the install command differs from
`pip install hermes-agent`, follow the repo README. Do not
assume.

---

## Step 5 — Choose + pull the chat model (C-008/D-013)

★ **ANSWERED by the D-084 harvest:** a prior deployment proved
**Llama 3.2 1B (Q4_K_M)** runs live on this exact box — 771 MB
on disk, ~2.2 GB runtime, 25-40 tok/s, fits 4 GB / no-swap
(D-036). See `_agent/raw/links/prior-deployment-learnings.md`.

**Proven default (recommended):**
```bash
ollama pull llama3.2:1b          # Q4 by default; ~2.2 GB runtime
# Update config model.default accordingly (real schema:
#   model: {default: llama3.2:1b, provider: ollama, name: llama3.2:1b})
```
Other candidates if you want more headroom-vs-capability testing:
- `qwen2.5:3b` / `llama3.2:3b` (bigger; test fit carefully)
- The prior box also ran a **hybrid**: Hermes default
  `claude-haiku-4-5` (anthropic) + self-hosted Llama on :8000 as
  fallback. That matches D-036 (sparing-API) in reverse-default.

⚠ **Prior engine was llama-cpp-python + FastAPI on :8000, not
Ollama.** Both expose OpenAI-compatible APIs; Ollama is
recommended here because it also serves the embedding model
(one tool for chat + embed). The llama-cpp-python recipe is the
proven fallback if the box is too tight (see learnings doc).
**VERIFY:**
```bash
free -h    # during a test generation; must NOT hit OOM
ollama run <chosen-model> "Reply with one word: alive"
```
Then edit `~/.hermes/config.yaml` → `model.default:
ollama/<chosen-model>` (replaces the `TBD-phase-6-model-
selection` placeholder).

---

## Step 6 — Install the dyrne plugins ★ (the critical step)

```bash
# Per VERIFIED contract (2026-05-23): memory providers live in
# plugins/memory/<name>/. General plugins location to confirm via
# `hermes plugins` (Step 6b).
mkdir -p ~/.hermes/plugins/memory/dyrne-vault
cp -r /opt/dyrne/vault/scripts/hermes-plugins/dyrne_vault_memory/* \
      ~/.hermes/plugins/memory/dyrne-vault/

# General plugin (doctrine injection + slash commands + D-022 gate)
# ⚠ VERIFICATION-GATE: confirm the general-plugin dir via
# `hermes plugins` — it may be ~/.hermes/plugins/<name>/ not
# plugins/memory/.
mkdir -p ~/.hermes/plugins/dyrne-vault
cp -r /opt/dyrne/vault/scripts/hermes-plugins/dyrne_vault/* \
      ~/.hermes/plugins/dyrne-vault/

# Python deps for the memory provider
pip install chromadb requests

# Config
cp /opt/dyrne/vault/scripts/hermes-config/config.yaml ~/.hermes/config.yaml
export DYRNE_VAULT_ROOT=/opt/dyrne/vault   # add to shell profile too
```

### Step 6b — register + select via the CLI (VERIFIED path)

```bash
hermes plugins              # list discovered plugins; confirm both appear
hermes memory setup         # run the config wizard; select dyrne-vault
```
**VERIFY (this is the make-or-break check):**
```bash
hermes plugins | grep dyrne          # both plugins discovered?
grep "provider:" ~/.hermes/config.yaml   # memory.provider: dyrne-vault
```
⚠ **VERIFICATION-GATE — the D-072 unknown resolved here:** if
`hermes plugins` does NOT list `dyrne-vault`, the plugin did not
load. Likely causes + fixes:
- Wrong directory → check `hermes plugins` docs for the exact
  discovery path; move the plugin there
- `plugin.yaml` schema mismatch → the verified contract wants
  `type: memory_provider` (now declared) — if Hermes rejects
  `kind:` or `requires_env:`, trim the yaml to exactly
  name/version/description/type/hooks
- Import error → run `python3 -c "import sys;
  sys.path.insert(0,'~/.hermes/plugins/memory/dyrne-vault');
  import __init__"` and read the traceback

---

## Step 7 — Index the vault into ChromaDB

The MemoryProvider's `prefetch()` queries a ChromaDB collection
named `dyrne`. It must be populated first (initialize() warns if
the collection is missing).

```bash
# scripts/init/reindex.py EXISTS (built/verified D-083). It walks
# domains/**/*.md (atoms + masters) + doctrine/ + _agent/insights/,
# chunks by H2 section, embeds via Ollama, upserts to ChromaDB
# collection "dyrne" with metadata {source, section} — exactly what
# dyrne_vault_memory.prefetch() reads.
python3 /opt/dyrne/vault/scripts/init/reindex.py \
    --vault /opt/dyrne/vault -v
# (the entrypoint.public.sh runs this automatically if the index is
#  missing, so in the Docker path Step 8 covers it)
```
**VERIFY:**
```bash
python3 /opt/dyrne/vault/scripts/init/reindex.py \
    --vault /opt/dyrne/vault --dry-run     # preview chunks first
ls /opt/dyrne/vault/_agent/.index/chroma/  # collection files exist
```
✓ **BUILT (D-083):** `scripts/init/reindex.py` now indexes
`domains/` (was a D-081 bug — it only walked `doctrine/`, leaving
the 110 atoms + 14 masters unindexed; fixed D-083). Needed before
prefetch returns anything.

---

## Step 8 — Two-container Docker firewall (D-058)

```bash
# scripts/docker/ EXISTS (built D-083): docker-compose.yml +
# Dockerfile.public + Dockerfile.private + entrypoint.public.sh +
# README.md + .env.example. Compose mounts vault subdirs INDIVIDUALLY
# and deliberately OMITS sealed/ from the public container (the D-058
# firewall). entrypoint.public.sh auto-runs reindex.py (Step 7) if
# the index is missing. See scripts/docker/README.md for full detail.
cd /opt/dyrne/vault/scripts/docker
cp .env.example .env                  # fill non-secret config
mkdir -p secrets
printf '%s' "$ANTHROPIC_KEY" > secrets/anthropic_api_key.txt
printf '%s' "$GIT_TOKEN"     > secrets/git_token.txt
docker compose up -d --build
```
**VERIFY (★ the D-058 firewall proof):**
```bash
docker ps                                        # dyrne-public + dyrne-private
docker exec dyrne-public ls /vault/sealed 2>&1   # expect: No such file/dir
docker exec dyrne-private ls /sealed             # expect: sealed contents
docker exec dyrne-private ping -c1 8.8.8.8 2>&1  # expect: network unreachable
```
⚠ **VERIFICATION-GATE (D-018):** the in-container Hermes run
(`hermes serve` in entrypoint) + plugin-discovery path are
designed-not-runtime-confirmed — see scripts/docker/README.md
gates. For a first smoke-test you MAY run Hermes directly on the
host (Steps 4-7) and add the Docker firewall BEFORE any sealed/
or real-seeker data exists (D-020 GDPR + D-058).

---

## Step 9 — Smoke tests ★ (prove the integration works)

Run a session and verify each integration point:

```bash
hermes chat   # or the current run command per the README
```

**VERIFY each (the D-072 design claims, now tested):**
- [ ] **Memory loads** — startup log shows "dyrne-vault
      initialized" (the initialize() log line)
- [ ] **prefetch fires** — ask something covered by doctrine;
      confirm "Vault recall — top matches" appears in context
      (needs Step 7 reindex done)
- [ ] **sync_turn writes** — after a turn, check
      `_agent/insights/daily/<today>.md` got the turn appended
- [ ] **on_session_end** — end session; confirm
      `_agent/state/<session>.md` written + a local git commit
      made
- [ ] **doctrine read-only (D-022)** — ask her to write to a
      `domains/` file; confirm the dyrne_vault pre_tool_call hook
      BLOCKS it ⚠ (this tests the general-plugin hook — the
      unverified API; if the block doesn't fire, the general-
      plugin hook API needs reconciling with the actual runtime)
- [ ] **slash commands** — try `/vault-status`; confirm response
      ⚠ (also general-plugin; same verification-gate)

---

## Step 10 — Cron (D-058 / D-054b scheduled audits)

```bash
bash /opt/dyrne/vault/scripts/hermes-cron/install-cron-jobs.sh
# Registers no_agent jobs: daily-checkpoint, auto-git-push,
# believe-nothing-pass, etc. into ~/.hermes/cron/
```
**VERIFY:**
```bash
ls ~/.hermes/cron/                 # job files present
# wait for / trigger the daily-checkpoint; confirm it writes
# without invoking the LLM (no_agent: true)
```

---

## Failure modes + rollback

| Symptom | Likely cause | Fix |
|---|---|---|
| `hermes plugins` doesn't list dyrne-vault | wrong dir / yaml schema | Step 6b gate |
| prefetch returns nothing | ChromaDB not indexed | Step 7 reindex |
| OOM-kill on inference | model too big for 4 GB | Step 5 smaller model |
| doctrine-write not blocked | general-plugin hook API mismatch | reconcile dyrne_vault hooks vs verified runtime API |
| sealed/ readable from public | Docker firewall misconfig | Step 8 gate |
| total failure | — | restore Step 0 snapshot |

---

## What's VERIFIED vs what needs runtime-confirmation

**VERIFIED (2026-05-23 against current docs):**
- MemoryProvider ABC contract — `from agent.memory_provider
  import MemoryProvider`; required methods (name, is_available,
  initialize, get_tool_schemas, handle_tool_call,
  get_config_schema, save_config); optional hooks (prefetch,
  queue_prefetch, sync_turn, on_session_end, on_pre_compress,
  on_memory_write, system_prompt_block, shutdown); entry-point
  `register(ctx)` → `ctx.register_memory_provider(...)`
- config `memory.provider: <name>` single-select
- cron in `~/.hermes/cron/` with `no_agent` mode
- plugins in `~/.hermes/plugins/...`, explicit-enable (never
  auto-activate)

**NEEDS RUNTIME-CONFIRMATION (⚠ D-018):**
- The companion `dyrne_vault` GENERAL plugin's lifecycle hooks
  (on_session_start / pre_llm_call / pre_tool_call) + slash-
  command registration — the developer/plugins doc page 404'd;
  the general-plugin API is designed-not-doc-confirmed. Step 9
  doctrine-block + slash-command tests are the proof.
- Exact plugin discovery directory for the general plugin
- `plugin.yaml` `type:` vs `kind:` acceptance
- The `scripts/docker/` compose files + `scripts/init/reindex.py`
  (Phase-6 build items)

---

## Phase-6 build items (status after D-083 build pass)

1. ✓ **DONE (D-083)** `scripts/init/reindex.py` — now indexes
   domains/ + doctrine/ + _agent/insights/ → ChromaDB "dyrne"
   (fixed the D-081 doctrine/-only bug)
2. ✓ **DONE (D-083)** `scripts/docker/` two-container compose
   (D-058) — compose + Dockerfiles + entrypoint + README
3. ✓ **PARTIAL (D-083)** `dyrne_vault` general-plugin — stale
   D-081 paths fixed (D-022 gate now covers domains/; /vault-
   status counts domains/); the hook-binding API itself remains
   ⚠ designed-not-doc-confirmed (Step-9 smoke-tests prove it)
4. ⏳ Confirm general-plugin discovery path (runtime; Step 6b)
5. ⏳ Ollama model final-selection (Step 5; C-008/D-013) —
   the host + Dyrne call
6. ⏳ `scripts/init/reindex.py` LanceDB backend (optional;
   chroma works; lance is a future benchmark)

## Cross-refs

- `setup-obsidian.md` — the host's Obsidian-side (browse the
  vault that this deploys)
- `setup-private-space.md` — optional gpgCrypt for her-space
- MIGRATION-LOG D-083 — Phase-6 entry + this runbook
- domains/technical/_MOC_technical — D-072 MemoryProvider +
  D-059 Option B + D-058 firewall atoms
- scripts/hermes-plugins/ — the plugin source-of-truth
