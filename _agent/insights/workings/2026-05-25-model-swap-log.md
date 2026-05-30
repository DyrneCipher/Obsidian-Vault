---
title: Model Swap Log
date: 2026-05-25
type: operational-note
tags: [model, ollama, openrouter, infrastructure]
---

# Model Swap Log

## Capability: Self-Service Model Swapping

Created `/opt/data/scripts/swap_model.py` to swap the default model in `/opt/data/config.yaml`.

Usage:
    python3 /opt/data/scripts/swap_model.py <model_id>

The gateway re-reads config.yaml at each session start, so the swap takes effect on the next new session (/reset or fresh conversation). A backup is saved to config.yaml.bak before each swap.

## Constraints

- **Cannot swap mid-session** — requires /model slash command or next session
- **Hermes VPS specs:** 1 vCPU, 3.8 GB RAM, no swap
- Ollama local inference not viable — even phi3:mini (3.5 GB) exceeds available RAM

## Model Registry (working notes)

| Model | Context | Cost | Uncensored | Viable? |
|-------|---------|------|------------|---------|
| openrouter/owl-alpha | 1M | paid | No | YES — current default |
| venice/uncensored:free (dolphin-mistral-24b) | 33K | free | Yes | Context too small for daily use |
| MartinRizzo/Regent-Dominique | huge | free | Yes | Needs 9 GB — removed, won't fit |
| phi3:mini | 128K | free | No | Needs 3.5 GB — removed, won't fit |
| dolphin-phi | 2K | free | Yes | Fits but too small quality-wise |

## Findings

- Ollama Cloud / local Ollama not viable on current VPS (4 GB RAM)
- OpenRouter is the only practical inference layer on this hardware
- Venice uncensored is useful for small uncensored tasks but lacks context for real work
- For local uncensored inference, VPS needs upgrade to 8+ GB RAM minimum
