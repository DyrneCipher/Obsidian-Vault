# Ollama Local Inference — Operational Notes

## Ollama CLI Quick Reference

```bash
# Check installed models
ollama list

# Pull a model
ollama pull <model>:<tag>

# Remove a model (frees disk + RAM)
ollama rm <model>:<tag>

# Run interactive
ollama run <model> "prompt"

# Check server status
ollama ps
```

## RAM Viability Check — ALWAYS do this before pulling

The most common failure mode: pulling a model that needs more RAM than available.

```bash
# Check available memory
free -h

# Check what's currently using memory
ps aux --sort=-%mem | head -10
```

**Rule of thumb:** A model needs its file size + ~20-30% overhead for KV cache and inference buffers. If the model is 2.2 GB on disk, it needs ~2.8-3.0 GB RAM available. With OS + Ollama server overhead (~300-500 MB), you need the model size + 1 GB headroom minimum.

**Check BEFORE pulling:**
1. Run `free -h` — look at `available` column, not `free`
2. Subtract ~500 MB for OS/Ollama overhead
3. The remainder is your max model size
4. If the model's listed size exceeds this, it will OOM

## Known Hardware Constraints

### Dyrne VPS (Hostinger KVM1)
- **RAM:** 3.8 GB total, ~2.6 GB available after OS
- **CPU:** 1 vCPU (AMD EPYC 9354P)
- **Swap:** None
- **Max viable model:** ~1.5 GB (Q2-Q3 quantized 1-2B models)
- **Models that WON'T work:** Anything over ~2 GB disk size
  - phi3:mini (2.2 GB disk, needs 3.5 GB RAM) — OOM
  - dolphin-phi (1.6 GB disk, needs 2.0 GB RAM) — OOM
  - Regent-Dominique (9.3 GB) — absurdly OOM
- **Verdict:** Local inference not viable on this VPS. Use OpenRouter.

## OpenRouter as Alternative

When local inference isn't viable, OpenRouter provides API access to the same models.

### Uncensored Models on OpenRouter

| Model | Size | Context | Cost | Notes |
|-------|------|---------|------|-------|
| `venice/uncensored:free` | 24B | 33K | Free | Only explicitly uncensored free model. 200 req/day limit. |
| `sao10k/Llama-3.3-Euryale-70B` | 70B | 131K | Paid | Creative/roleplay, actively maintained |
| `sao10k/Llama-3-8B-Lunaris` | 8B | ~65K | $0.04/M tokens | Good creativity-logic balance, cheap |
| `thedrummer/Cydonia-24B-v4.1` | 24B | 131K | Paid | Strong prompt adherence, creative writing |

### OpenRouter Free Tier (20 models, May 2026)
- Rate limits: 20 req/min, 200/day per model
- Best free models: `openrouter/owl-alpha` (1M context), `deepseek/deepseek-v4-flash:free` (1M context), `qwen/qwen3-coder:free` (1M context)
- Full list: https://openrouter.ai/api/v1/models (filter by `:free`)

## Model Selection for Constrained Hardware

If you have 4 GB RAM and want local inference:

| Model | Disk Size | Min RAM | Quality | Notes |
|-------|-----------|---------|---------|-------|
| `tinyllama:1.1b` | 638 MB | ~1.2 GB | Low | Fits easily, 2K context, basic tasks only |
| `qwen2.5:1.5b-instruct` | ~1.0 GB | ~1.8 GB | Low-Med | Better than tinyllama, still limited |
| `phi3:mini` Q2_K | ~1.5 GB | ~2.2 GB | Medium | Best quality that might fit on 4 GB |

**Recommendation for 4 GB VPS:** Don't bother. The models that fit are too limited for serious work. Use OpenRouter instead.

## Cleanup Pattern

When a model doesn't fit:

```bash
# Stop the model if running
ollama stop <model>

# Remove it
ollama rm <model>

# Verify cleanup
ollama list
free -h
```
