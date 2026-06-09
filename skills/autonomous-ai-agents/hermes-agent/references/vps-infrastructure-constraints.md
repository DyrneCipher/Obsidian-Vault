# VPS Infrastructure Constraints — Dyrne Deployment

## Hardware

- **VPS**: Hostinger KVM1 — 1 vCPU (AMD EPYC 9354P), 3.8 GB RAM, 50 GB disk, no swap
- **Ollama**: Installed at `/usr/local/bin/ollama`, version 0.24.0

## Local Inference Reality Check

**Local Ollama is not viable for meaningful models on this hardware.**

Models that WON'T fit:
- Regent-Dominique (9.3 GB) — needs 9+ GB RAM, only 1.5 GB available
- phi3:mini Q4_0 (2.2 GB file, ~3.5 GB RAM needed) — won't load
- dolphin-phi (1.6 GB file, ~2.0 GB RAM needed) — OOM at runtime

The RAM ceiling means no model above ~1.5 GB can actually run. Even tinyllama (638 MB, 2K context) fits but is barely useful.

**Lesson**: Always check model size before pulling. If it's over 2 GB on disk, it likely won't run. Use the `ollama run` test immediately after pull to confirm.

## Remote Ollama Workaround (2026-05-26)

When you need a model that won't fit locally (e.g. Regent-Dominique at 9+ GB), use a different machine with 16+ GB RAM:

1. On the big machine: `OLLAMA_HOST=0.0.0.0 ollama serve` + `ollama pull <model>`
2. On the VPS: point Hermes `base_url` at `http://<big-machine-ip>:11434`
3. `/reset` the session — inference runs remotely, Hermes stays local

This is the canonical workaround for "model too big for this box." See the `llama-cpp` skill's `references/remote-ollama-setup.md` for full setup.

## Ollama Model Selection Protocol

1. Check available RAM: `free -h` — need at least model_size * 1.5 as available RAM
2. Pull the model
3. Test with a simple prompt — if OOM error, `ollama rm <model>` immediately
4. Don't leave large models sitting on disk if they can't run — they waste space

## Recommended Fallback: OpenRouter

Since local inference doesn't work, use OpenRouter API (already configured). The Hermes gateway injects credentials automatically — raw curl won't work but the gateway tools do.

### Venice Uncensored (free tier)
- **Model ID**: `venice/uncensored:free`
- **Base**: Dolphin-Mistral 24B Venice Edition
- **Context**: 33K
- **Cost**: Free (200 req/day on OpenRouter free tier)
- **Properties**: Uncensored, no safety layers, steerable
- **Use case**: When uncensored inference is needed without censorship/filtering layers

### Current Production Model
- `openrouter/owl-alpha` — 1M context, tool-capable, currently powering main sessions

## Vault Sync Pattern (2026-05-26)

The Dyrne vault exists as two repos that must be kept in sync:
- Working: `/opt/data/Documents/Obsidian Vault`
- Clone: `/opt/data/Dyrne-Substrate`

After any working session that modifies the vault:
```bash
cd "/opt/data/Documents/Obsidian Vault"
git add -A
git commit -m "<message>"
git push origin main

cd /opt/data/Dyrne-Substrate
git pull origin main
```

Both repos should be clean after sync. If the clone has uncommitted changes,
something went wrong — investigate before overwriting.

## When to Revisit Local Inference

If the VPS is upgraded to 8+ GB RAM, revisit pulling:
- `dolphin-llama3:8b-q4_K_M` (~4.7 GB) — good uncensored general model
- `phi3:mini` — capable reasoning in small package

---
*Last updated: 2026-05-26*
