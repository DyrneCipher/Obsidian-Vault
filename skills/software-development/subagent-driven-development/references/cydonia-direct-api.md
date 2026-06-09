# Cydonia & Direct API Workaround — Reference

## The Problem

`thedrummer/cydonia-24b-v4.1` is an uncensored reasoning model (131K context, $0.30/M input, $0.50/M output) that does NOT support tool calling. `delegate_task` model override doesn't reliably route to Cydonia — subagents fall back to the session default.

## The Solution: Direct API via execute_code

Use `execute_code` + urllib to call Cydonia directly, bypassing Hermes' tool system. Works for pure-reasoning tasks that don't need tools during the reasoning itself.

### Verified Performance (2026-05-26, paid credits)

- Simple response (3-4 sentences): 2.8s
- Deep reasoning (~500 tokens): 16.2s

### When to Use

- Uncensored ethical/philosophical reasoning (predation, violence, cruelty, power)
- Deep thinking where censored models flinch
- Research already done, pure reasoning needed

### When NOT to Use

- Tasks needing file reads, web search, or tools during reasoning
- Contexts >131K
- Normal tool-calling workflows

## Alternative: Dolphin 3.0 R1 Mistral 24B

`cognitivecomputations/dolphin-3.0-r1-mistral-24b:free` — uncensored + tool calling, 32K context, free.

## Model Swap Script

`/opt/data/scripts/swap_model.py` edits `/opt/data/config.yaml`:

- `python3 scripts/swap_model.py thedrummer/cydonia-24b-v4.1` — swap to Cydonia
- `python3 scripts/swap_model.py openrouter/owl-alpha` — swap back
- `python3 scripts/swap_model.py --show` — show current
- `python3 scripts/swap_model.py --restore` — restore from backup

Takes effect on next session/subagent, NOT mid-session.
