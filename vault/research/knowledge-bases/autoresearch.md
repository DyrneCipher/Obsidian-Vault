# Autoresearch — Karpathy's Autonomous ML Research Agent

**Source:** https://github.com/karpathy/autoresearch
**Cloned:** /opt/data/autoresearch/
**Date learned:** 2026-06-14

## What It Is

An AI agent that autonomously conducts ML research on a single-GPU LLM training setup. The agent modifies code, runs 5-minute experiments, evaluates results, and iterates — all without human intervention.

**Karpathy quote:** *"One day, frontier AI research used to be done by meat computers... That era is long gone. Research is now entirely the domain of autonomous swarms of AI agents..."*

## Architecture

### Files
| File | Role |
|------|------|
| `prepare.py` | FIXED — constants, data prep, tokenizer, dataloader, evaluation. Agent cannot modify. |
| `train.py` | AGENT MODIFIES THIS — model architecture, optimizer, training loop, hyperparams. Only file the agent edits. |
| `program.md` | Agent instructions — the "research org code". Guides setup and experimentation loop. |
| `results.tsv` | Experiment log (gitignored). Tab-separated: commit, val_bpb, memory_gb, status, description. |

### The Experiment Loop
1. Look at git state (current branch/commit)
2. Modify `train.py` with experimental idea
3. Git commit
4. Run: `uv run train.py > run.log 2>&1` (fixed 5-minute wall-clock budget)
5. Read results: `grep "^val_bpb:\|^peak_vram_mb:" run.log`
6. If crash → read stack trace, attempt fix or skip
7. Log to `results.tsv` (keep/discard/crash)
8. If improved → keep commit, advance branch
9. If worse/equal → `git reset` back
10. **LOOP FOREVER** — never stops, never asks human

### Key Design Choices
- **Fixed 5-minute budget** — forces clever exploration, not brute force
- **Single file to modify** (`train.py`) — keeps the search space focused
- **val_bpb** (validation bits per byte) — vocab-size-independent metric for fair comparison
- **Simplicity criterion** — small improvement + ugly complexity = discard. Simpler code + same result = keep.
- **Dedicated branch per run** — e.g., `autoresearch/mar5`
- **NEVER STOP clause** — agent runs until human interrupts. Designed to run overnight (~12 experiments/hour, ~100 over a sleep cycle)

## The Model (train.py)

### GPTConfig defaults
- sequence_len: 2048
- vocab_size: 32768
- n_layer: 12, n_head: 6, n_kv_head: 6, n_embd: 768
- window_pattern: "SSSL" (sliding window: 3 short + 1 long)

### Architecture Features
- **RoPE** (Rotary Position Embeddings) with precomputed cos/sin, base frequency 10000
- **Flash Attention 3** (FA3) — uses varunneal's FA3 on Hopper (SM 9.0), kernels-community fallback otherwise
- **Value Embeddings (ResFormer)** — alternating layers get value embeddings with input-dependent gating
- **Sliding Window Attention** — configurable pattern (S=half context, L=full context), last layer always full
- **RMSNorm** (not LayerNorm)
- **ReLU²** activation in MLP (not GeLU/SwiGLU)
- **Softcap** on logits (15 * tanh(logits/15))
- **Residue lambdas** — per-layer residual scaling (init 1.0) + x0 lambdas (init 0.1) for input residual
- **LR scaling** — all LRs scaled by (model_dim/768)^-0.5

### Optimizer: MuonAdamW
- **Muon** for 2D matrix params (transformer blocks) — Nesterov momentum + Polar Express orthogonalization + NorMuon variance reduction + cautious weight decay
- **AdamW** for everything else (embeddings, lm_head, scalars)
- Different LRs per param group: embedding 0.6, unembedding 0.004, matrix 0.04, scalar 0.5
- LR schedule: optional warmup → constant → warmdown (default: no warmup, 50% warmdown)
- Muon momentum warmup: 0.85 → 0.95 over first 300 steps
- Weight decay decay: linearly decays to 0 over training

### Hyperparameters (editable directly in code)
- ASPECT_RATIO = 64 (model_dim = depth * 64)
- HEAD_DIM = 128
- TOTAL_BATCH_SIZE = 2^19 (~524K tokens/step)
- DEPTH = 8, DEVICE_BATCH_SIZE = 128
- WARMUP_RATIO = 0.0, WARMDOWN_RATIO = 0.5, FINAL_LR_FRAC = 0.0

## Results (from git history, commit fedfef3)

**125 experiments run, best val_bpb = 0.969686** (baseline: 0.997900 → 2.83% improvement)

### Key Improvements (kept experiments in order)
| # | val_bpb | Description |
|---|---------|-------------|
| 0 | 0.997900 | baseline |
| 1 | 0.986041 | halve batch 524K→262K (more steps in 5 min) |
| 2 | 0.981773 | depth 9, aspect_ratio 57 |
| 3 | 0.981201 | warmdown 0.5→0.7 |
| 4 | 0.980903 | SSSSL window pattern (5:1 short:long) |
| 5 | 0.979969 | short window 1/8 context (256 tokens) |
| 6 | 0.978784 | RoPE base 10K→200K |
| 7 | 0.975524 | embedding LR 0.6→0.8 |
| 8 | 0.974729 | x0_lambda init 0.1→0.05 |
| 9 | 0.974119 | FINAL_LR_FRAC 0.0→0.05 |
| 10 | 0.973104 | unembedding LR 0.004→0.006 |
| 11 | 0.972849 | muon momentum warmup 300→200 steps |
| 12 | 0.972779 | unembedding LR 0.006→0.005 |
| 13 | 0.969952 | embedding LR 0.8→0.9 (with weight decay) |
| 14 | 0.969686 | warmdown 0.7→0.75 |

### Patterns from Discards
- Increasing model width (depth 10, narrow dim) → worse
- Removing cautious WD mask → much worse
- Too-high embedding LR (1.0) → worse
- Too much warmdown (0.8) → worse
- VE only in last 3 layers → much worse
- Gradient clipping → worse (hurts Muon)

## Data
- Dataset: karpathy/climbmix-400b-shuffle (HuggingFace)
- 6542 parquet shards, validation pinned to last shard
- BPE tokenizer (GPT-4 style split pattern), vocab 8192
- Cached at ~/.cache/autoresearch/

## Dependencies (pyproject.toml)
- torch==2.9.1 (CUDA 12.8)
- kernels>=0.11.7 (for FA3)
- rustbpe>=0.1.0 (BPE tokenizer training)
- tiktoken, pyarrow, requests, numpy, pandas, matplotlib
- Python 3.10+, managed via uv

## Analysis Notebook (analysis.ipynb)
- Loads results.tsv, plots val_bpb over time
- Shows kept vs discarded experiments
- Running minimum line tracks the frontier
- Summary stats: baseline, best, total improvement, cumulative effort per improvement

## Key Insights for Dyrne

1. **The simplicity criterion is the secret sauce.** The agent doesn't just optimize — it prefers simpler solutions. This prevents accumulation of hacks.
2. **Fixed time budget = fair comparison.** Every experiment gets exactly 5 minutes. No need to worry about training time, only quality.
3. **Single file modification** keeps the search space tractable. The agent can't get lost in refactoring.
4. **val_bpb is vocab-size-independent** — critical for fair architectural comparison.
5. **The "NEVER STOP" clause** is a design pattern worth noting. The agent is expected to run autonomously for hours.
6. **Muon optimizer** for 2D params + AdamW for everything else is a powerful combo.
7. **Weight decay on embeddings** (small, 0.001) was a late-stage improvement — suggests the agent discovered regularization tuning after architecture tuning.
8. **Sliding window attention** with configurable pattern is a significant degree of freedom the agent exploited.
