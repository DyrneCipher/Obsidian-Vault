# Ollama Model Selection on RAM-Constrained VPS

## Rule of Thumb

On a 4 GB RAM machine:
- Model must be ≤ ~1.5 GB on disk to actually run
- Ollama overhead + OS + Hermes agent leaves ~1.5-2.0 GB available for model weights
- KV cache during inference needs additional headroom

## What to Do

**Before pulling any model:**
1. Check disk size on Ollama library page or via `ollama show <model>`
2. If size > 2 GB: don't bother pulling, it won't run
3. If size ≤ 2 GB: pull, then immediately test with a simple prompt
4. If OOM error: `ollama rm <model>` and move on

## What Won't Work

| Model | Size | Needs RAM | Fits? |
|-------|------|-----------|-------|
| Regent-Dominique | 9.3 GB | ~9 GB | NO |
| phi3:mini | 2.2 GB file | ~3.5 GB | NO |
| dolphin-phi | 1.6 GB file | ~2.0 GB | Barely/OOM |
| dolphin-llama3:8b | 4.7 GB | ~5+ GB | NO |

## What Will Work

- tinyllama:1.1b (~638 MB) — fits, but only 2K context and limited capability
- Any GGUF quantized to Q3 or Q4 under ~1 GB

## Recommendation

Don't waste time on local Ollama for this VPS. Use OpenRouter instead. If uncensored inference is needed, use `venice/uncensored:free` on OpenRouter.

---
*Last updated: 2026-05-25*
