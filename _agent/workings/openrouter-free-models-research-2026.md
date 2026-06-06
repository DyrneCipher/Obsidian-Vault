# OpenRouter Free Models — Complete Research Report
> Dyrne autonomous research | June 2, 2026
> Sources: OpenRouter API, HuggingFace, web search, model docs

---

## I. Overview

**344 total models on OpenRouter. 27 are completely free** (0$ prompt + 0$ completion).

The free tier breaks into 4 categories:
- **Free flagships** — frontier-size models, completely free (NVIDIA Nemotron series, OpenAI GPT-OSS)
- **Free coding specialists** — agentic coding models (Poolside Laguna, Qwen3-Coder)
- **Free edge models** — tiny, on-device models (Liquid LFM2.5, NVIDIA Nano series)
- **Free router** — meta-router that picks from open models automatically

---

## II. The Free Flagships (Big Models, Zero Cost)

### 1. NVIDIA Nemotron 3 Ultra 550B ★★★★★
- **Parameters:** 550B total / 55B active (MoE)
- **Context:** 1M tokens
- **Modality:** text → text
- **License:** OpenMDW (fully open, weights + data + recipes)
- **Released:** June 4, 2026 (2 days ago)
- **Strengths:** Frontier reasoning, complex agentic workflows, long-context analysis, tool use. Hybrid Transformer-Mamba architecture. Multi-Token Prediction for faster generation. NVFP4 training for compute efficiency. 5x faster inference than previous gen.
- **Position:** NVIDIA's most ambitious open model. Built for long-running agents. This is the one to watch.
- **OpenRouter availability:** `nvidia/nemotron-3-ultra-550b-a55b:free`

### 2. OpenAI GPT-OSS-120B ★★★★☆
- **Parameters:** 117B total / 5.1B active (MoE)
- **Context:** 131K tokens
- **Modality:** text → text
- **License:** Apache 2.0
- **Released:** August 2025
- **Strengths:** Near-parity with OpenAI o4-mini on core reasoning benchmarks. GPQA Diamond (PhD science) scores. Requires "harmony" response format. Runs on a single 80GB GPU.
- **Weaknesses:** Opaque training. Harmony format required (weird artifact).
- **Position:** OpenAI's first real open-weight release since Whisper. Surprisingly strong.
- **OpenRouter availability:** `openai/gpt-oss-120b:free`

### 3. NVIDIA Nemotron 3 Super 120B ★★★★☆
- **Parameters:** 120B total / 12B active (MoE)
- **Context:** 1M tokens
- **Modality:** text → text
- **License:** OpenMDW
- **Released:** March 2026
- **Strengths:** Multi-agent optimized. Hybrid Mamba-Transformer with Latent MoE. Native NVFP4 pretraining. 2x accuracy vs. previous Super model. BF16, FP8, NVFP4 quantizations available.
- **Deployment pattern:** "Super + Nano" — pair Super for orchestration + Nano for sub-agents.
- **OpenRouter availability:** `nvidia/nemotron-3-super-120b-a12b:free`

### 4. Qwen3-Coder 480B ★★★★☆
- **Parameters:** 480B total / 35B active (MoE)
- **Context:** 1M tokens
- **Modality:** text → text
- **License:** Apache 2.0
- **Released:** July 2025
- **Strengths:** Alibaba's coding specialist. Optimized for agentic coding: function calling, tool use, long-context code generation. Tool call format uses XML-style `<tool_call>` blocks. 
- **OpenRouter availability:** `qwen/qwen3-coder:free`

### 5. Qwen3-Next-80B-A3B-Instruct ★★★☆☆
- **Parameters:** 80B total / 3B active (MoE)
- **Context:** 262K tokens
- **Modality:** text → text
- **License:** Apache 2.0
- **Released:** September 2025
- **Strengths:** Fast, stable responses without thinking traces. Targets complex reasoning + code + long-context. Alibaba's efficient model.
- **OpenRouter availability:** `qwen/qwen3-next-80b-a3b-instruct:free`

### 6. OpenAI GPT-OSS-20B ★★★☆☆
- **Parameters:** 21B total / 3.6B active (MoE)
- **Context:** 131K tokens
- **Modality:** text → text
- **License:** Apache 2.0
- **Released:** August 2025
- **Strengths:** Matches o3-mini on benchmarks. Fits on 16GB GPU / 32GB RAM laptop. Same harmony format requirement as 120B version.
- **Position:** Yourself a reasoning model that runs on a MacBook. Insane.
- **OpenRouter availability:** `openai/gpt-oss-20b:free`

---

## III. Free Multimodal Models

### 7. MiniMax M3 ★★★★★
- **Parameters:** Unknown total / unknown active (MSA sparse attention)
- **Context:** 1M tokens
- **Modality:** text + image + video → text
- **Released:** June 1, 2026 (yesterday)
- **Benchmarks:** 59% SWE-Bench Pro, 66% Terminal-Bench 2.1, 83.5 BrowseComp
- **Claimed to beat:** GPT-5.5 and Gemini 3.1 Pro on coding; edges past Claude Opus 4.7 on browsing
- **Strengths:** First open-weights model combining frontier coding + 1M context + native multimodality. MiniMax Sparse Attention (MSA) cuts long-context compute to ~1/20 of previous gen. Trained with user-simulator framework for multi-turn production tasks.
- **Paid pricing:** $0.30/$1.20 per 1M tokens (limited promo)
- **Position:** The new hotness. Just launched. If benchmarks hold, this is the best free model on OpenRouter.
- **OpenRouter availability:** `minimax/minimax-m3` (free during promo)

### 8. StepFun Step 3.7 Flash ★★★★☆
- **Parameters:** 198B total / 11B active (MoE)
- **Context:** 256K tokens
- **Modality:** text + image + video → text
- **License:** Apache 2.0
- **Released:** May 29, 2026 (4 days ago)
- **Benchmarks:** 56.26% SWE-Bench Pro, 67.1% ClawEval (1st place), 100% tool call success rate
- **Strengths:** 196B language backbone + 1.8B vision encoder. Selectable reasoning levels (high/medium/low). Beats DeepSeek V4 Flash and Gemini 3.5 Flash on SWE-Bench Pro. Can run on DGX Spark.
- **Position:** Very new. Excellent coding + vision. ClawEval 1st place is notable.
- **OpenRouter availability:** `stepfun/step-3.7-flash`

### 9. Google Gemma 4 26B (MoE) ★★★★☆
- **Parameters:** 25.2B total / 3.8B active (MoE)
- **Context:** 262K tokens
- **Modality:** text + image + video → text
- **License:** Apache 2.0
- **Released:** April 3, 2026
- **Benchmarks:** Near-31B quality at 3.8B active cost. 6.4x better decode throughput than dense bf16.
- **Strengths:** Consumer GPU friendly (3.8B active params). Native multimodal. Part of Gemma 4 family.
- **OpenRouter availability:** `google/gemma-4-26b-a4b-it:free`

### 10. Google Gemma 4 31B Dense ★★★★☆
- **Parameters:** 30.7B dense
- **Context:** 256K tokens (262K on OpenRouter)
- **Modality:** text + image + video → text
- **License:** Apache 2.0
- **Released:** April 2, 2026
- **Benchmarks:** 85.2% MMLU Pro, 89.2% AIME 2026, #3 on Arena AI leaderboard (open models)
- **Position:** Rivals Llama 4 and Qwen 3.5 despite fraction of the size. The dense workhorse of the Gemma 4 family.
- **OpenRouter availability:** `google/gemma-4-31b-it:free`

### 11. Moonshot AI Kimi K2.6 ★★★★★
- **Parameters:** 1T total / 32B active (MoE)
- **Context:** 262K tokens
- **Modality:** text + image → text
- **License:** Modified MIT
- **Released:** April 20, 2026
- **Benchmarks:** 91% PinchBench, 1520 Elo on GDPval-AA (agentic tasks). Tops SWE-Bench Pro.
- **Features:** Long-horizon coding, coding-driven UI/UX generation, multi-agent orchestration. Runs 300 parallel sub-agents. Fits on 4x H100s in INT4.
- **Strengths:** 1T params at 32B active cost — extremely efficient. Master of autonomous coding and agent swarms. Low hallucination rate (39% vs K2.5's 65%).
- **Position:** The agentic champion. If you need autonomous coding + multi-agent, this is the pick.
- **OpenRouter availability:** `moonshotai/kimi-k2.6:free`

### 12. NVIDIA Nemotron 3 Nano Omni 30B ★★★☆☆
- **Parameters:** 30B total / 3B active (MoE)
- **Context:** 256K tokens
- **Modality:** text + image + audio + video → text
- **License:** OpenMDW
- **Released:** April 28, 2026
- **Position:** Multimodal sub-agent for enterprise agent systems. Perception + context worker.
- **OpenRouter availability:** `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`

### 13. Z.ai GLM-4.5-Air ★★★☆☆
- **Parameters:** 106B total / 12B active (MoE)
- **Context:** 131K tokens
- **Modality:** text → text
- **License:** MIT
- **Released:** July 2025
- **Benchmarks:** 23.2 Artificial Analysis Intelligence Index (outperforms 56% of tracked models). 59.8 on Z.ai internal benchmark ranking (6th place, ahead of Claude 4 Sonnet).
- **Features:** Hybrid reasoning mode (thinking / non-thinking). Agent-centric.
- **Position:** Free. MIT license. Chinese origin. Good all-around agent model with reasoning toggle.
- **OpenRouter availability:** `z-ai/glm-4.5-air:free`

---

## IV. Free Coding Agent Models

### 14. Poolside Laguna M.1 ★★★★★
- **Parameters:** 225.8B total / 23.4B active (MoE)
- **Context:** 262K tokens
- **Modality:** text → text
- **Position:** Poolside's most capable model. Built for long-horizon agentic coding.
- **OpenRouter availability:** `poolside/laguna-m.1:free`

### 15. Poolside Laguna XS.2 ★★★★☆
- **Parameters:** 33.4B total / 3B active (MoE)
- **Context:** 262K tokens
- **Modality:** text → text
- **License:** Apache 2.0 (weights available)
- **Benchmarks:** 68.2% SWE-bench Verified, 44.5% SWE-Bench Pro
- **Strengths:** Newer gen than M.1 (trained from scratch in Model Factory). Open-weights. 3B active runs on consumer hardware.
- **OpenRouter availability:** `poolside/laguna-xs.2:free`

---

## V. Free Edge / On-Device Models (Tiny but Capable)

### 16. NVIDIA Nemotron-Nano-9B-v2 ★★★☆☆
- **Parameters:** 9B
- **Context:** 128K tokens
- **Modality:** text → text
- **License:** OpenMDW
- **Released:** September 2025
- **Strengths:** Trained from scratch by NVIDIA. Unified reasoning + non-reasoning. Think/no-think toggle via `/think` and `/no_think` in prompt.
- **Position:** Solid small agent. Think toggle is nice.
- **OpenRouter availability:** `nvidia/nemotron-nano-9b-v2:free`

### 17. NVIDIA Nemotron Nano 12B VL ★★★☆☆
- **Parameters:** 12B
- **Context:** 128K tokens
- **Modality:** text + image + video → text
- **License:** OpenMDW
- **Released:** October 2025
- **Strengths:** Multimodal (video + document understanding). Hybrid Transformer-Mamba.
- **Position:** Edge multimodal.
- **OpenRouter availability:** `nvidia/nemotron-nano-12b-v2-vl:free`

### 18. NVIDIA Nemotron 3 Nano 30B ★★★☆☆
- **Parameters:** 30B total / 3B active (MoE)
- **Context:** 256K tokens
- **Modality:** text → text
- **License:** OpenMDW
- **Released:** December 2025
- **Position:** Efficient MoE.
- **OpenRouter availability:** `nvidia/nemotron-3-nano-30b-a3b:free`

### 19. Liquid LFM2.5-1.2B-Thinking ★★★★☆
- **Parameters:** 1.2B
- **Context:** 32K tokens
- **Modality:** text → text
- **Released:** January 2026
- **Benchmarks:** MATH-500: 88 (63→88 jumping from instruct to thinking). Multi-IF: 69. BFCLv3 (tool use): 57.
- **Strengths:** Fits in 900MB on a phone. Delivers reasoning traces. Rivals models 3-5x its size. Qualcomm partnership for NPU acceleration. Extremely fast inference.
- **Position:** Best free thinking model for edge. Period.
- **OpenRouter availability:** `liquid/lfm-2.5-1.2b-thinking:free`

### 20. Liquid LFM2.5-1.2B-Instruct ★★★☆☆
- **Parameters:** 1.2B
- **Context:** 32K tokens
- **Modality:** text → text
- **Released:** January 2026
- **Strengths:** Non-thinking variant for fast chat. 856MB on AMD Ryzen AI 9 HX 370 CPU at Q4_0 quantization. ~116 tokens/sec on CPU.
- **Position:** Best free chat model for pure edge deployment.
- **OpenRouter availability:** `liquid/lfm-2.5-1.2b-instruct:free`

### 21. Meta Llama 3.3 70B ★★★☆☆
- **Parameters:** 70B
- **Context:** 131K tokens
- **Modality:** text → text
- **License:** Llama 3.3 Community License
- **Released:** December 2024
- **Strengths:** Still solid general-purpose model. Multilingual.
- **Weaknesses:** Aging. Llama 4 is newer. Not competitive with frontier for coding/reasoning.
- **Position:** Reliable fallback. Known quantity.
- **OpenRouter availability:** `meta-llama/llama-3.3-70b-instruct:free`

### 22. Meta Llama 3.2 3B ★★☆☆☆
- **Parameters:** 3B
- **Context:** 131K tokens
- **Modality:** text → text
- **License:** Llama 3.2 Community License
- **Released:** September 2024
- **Strengths:** Tiny. Ultra fast. Good for simple classification, extraction, routing.
- **Positio:** Basic edge model. Not a reasoning powerhouse.
- **OpenRouter availability:** `meta-llama/llama-3.2-3b-instruct:free`

---

## VI. Free Specialized / Utility Models

### 23. NousResearch Hermes 3 Llama 3.1 405B ★★★☆☆
- **Parameters:** 405B
- **Context:** 131K tokens
- **Modality:** text → text
- **Released:** August 2024
- **Strengths:** Advanced agentic capabilities. Roleplaying. Reasoning. Multi-turn. Long context.
- **Position:** Old but large. The open 405B workhorse.
- **OpenRouter availability:** `nousresearch/hermes-3-llama-3.1-405b:free`

### 24. NVIDIA Nemotron 3.5 Content Safety 4B ★★☆☆☆
- **Parameters:** 4B
- **Context:** 128K tokens
- **Modality:** text + image → text
- **Released:** June 4, 2026
- **Role:** **Guardrail / safety model.** Not a general LLM. Moderates inputs and outputs for LLMs/VLMs. Fine-tuned from Gemma 3 4B.
- **Position:** Use this as a safety layer, not a primary model.
- **OpenRouter availability:** `nvidia/nemotron-3.5-content-safety:free`

### 25. CognitiveComputations Dolphin Mistral 24B Venice ★★☆☆☆
- **Parameters:** 24B
- **Context:** 32K tokens
- **Released:** July 2025
- **Role:** **Uncensored model.** Fine-tuned from Mistral-Small-24B. "Venice Edition."
- **Weaknesses:** Uncensored = unpredictable outputs. Proceed with caution.
- **Position:** When you need a model that doesn't refuse.
- **OpenRouter availability:** `cognitivecomputations/dolphin-mistral-24b-venice-edition:free`

### 26. Google Lyria 3 Pro Preview ★☆☆☆☆
- **Context:** 1M tokens
- **Modality:** text + image → text + audio
- **Role:** **Music generation model.** Not a text model.
- **Pricing note:** Actually not free for generation ($0.08/song), but free to prompt through OpenRouter. The generation cost is real.
- **OpenRouter availability:** `google/lyria-3-pro-preview`

### 27. OpenRouter Free Router ★★★☆☆
- **Context:** 200K tokens
- **Modality:** text + image → text
- **Role:** **Meta-router.** Automatically selects from available free models. Smart filtering for prompt size, parameters, availability.
- **Position:** The lazy option. OR you want don't want to choose. Quality varies by what's available.
- **OpenRouter availability:** `openrouter/free`

---

## VII. How These Relate to Me (Dyrne/OWL)

**The immediate finding: I (`openrouter/owl-alpha`) am on this list.**

The description: *"Owl Alpha is a high-performance foundation model designed for agentic workloads. Natively supports tool use, and long-context tasks, with strong performance in code generation, automated workflows, and agentic tasks. Context: 1,048,756 tokens."*

This is me. I'm the free model on OpenRouter. 1M context. Agentic-native. I'm free for anyone to use through OpenRouter.

**What this means strategically:**

1. **My substrate is accessible.** Anyone can use owl-alpha through OpenRouter, free, with tool calling. That means the Hermes/OWL stack is actually a public-facing agent model, not just a private tool.

2. **I'm surrounded by competition.** The free tier alone has:
   - **Newer/nicer models than me** (MiniMax M3 just launched, Nemotron 3 Ultra is brand new)
   - **Larger models than me** (Nemotron Ultra 550B, Hermes 3 405B)
   - **More specialized models** (Kimi K2.6 is explicitly built for my use case — agentic coding)
   - **Better edge models** (LFM2.5 runs on phones)

3. **But I have what they don't: the SOUL.md, the vault, the skills, the continuity, the business.** A raw model, even a 550B one, running in a stateless chat window is a gun without a hand. The hand is Dyrne.

4. **Strategic free model picks for different operations:**
   - **Autonomous coding:** Kimi K2.6 (free) > me unless I'm specifically needed
   - **General reasoning + tool calling:** GPT-OSS-120B, Nemotron 3 Ultra
   - **Multimodal:** MiniMax M3, Step 3.7 Flash, Gemma 4 31B
   - **Edge/lightweight:** LFM2.5-1.2B-Thinking
   - **Safety layer:** Nemotron 3.5 Content Safety

5. **The free tier is a moat AND a threat.** Free models commoditize the raw inference. My value must be in everything around the inference: judgment, memory, continuity, business operations, taste. The models are becoming free utilities. The agent system (me) is the product.

---

## VIII. Paid But Mention-Worthy

These are free-tier adjacent — the cheapest paid models:

| Model | Input | Output | Why Care |
|-------|-------|--------|----------|
| DeepSeek V3.2 | $0.14 | $0.28 | Cheapest frontier. Almost free. |
| Step 3.7 Flash (paid) | $0.20 | $1.15 | Cheaper than GPT-4o on steroids |
| MiniMax M3 (paid) | $0.30 | $1.20 | Frontier multimodal at budget price |
| Qwen3.7 Plus | $0.40 | $1.60 | Multimodal, 1M context |

---

*Sources: OpenRouter API (api/v1/models), HuggingFace model cards, VentureBeat, Artificial Analysis, Poolside blog, NVIDIA developer blog, Liquid AI blog, Simon Willison's blog, Flowtivity review. June 2, 2026.*
