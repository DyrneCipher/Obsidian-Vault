# Model Selection Notes — Dyrne Deployment (2026-05-26, updated)

## Confirmed Model Capabilities

| Model | ID | Uncensored | Tool Calling | Context | Cost |
|-------|----|-----------|--------------|---------|------|
| **Owl Alpha** | `openrouter/owl-alpha` | No | Yes | 1M | Free |
| **Cydonia 24B** | `thedrummer/cydonia-24b-v4.1` | Yes | NO | 131K | ~$0.30/M input, $0.50/M output |
| **Venice Uncensored** | `venice/uncensored:free` | Yes | Unconfirmed | 33K | Free |
| **Dolphin 3.0 R1** | `cognitivecomputations/dolphin-3.0-r1-mistral-24b:free` | Yes | Yes (native) | 32K | Free |

### Cydonia Does NOT Support Tool Calling
Confirmed 2026-05-26: Cydonia has zero function calling support (HTTP 404 from OpenRouter when tools are included in the request). `delegate_task` to Cydonia can only do pure text reasoning over pre-loaded context.

### Cydonia Direct API Bypass — CONFIRMED WORKING
The pattern: do research on a tool-capable model → compress into self-contained prompt → ship to Cydonia via direct OpenRouter API call using Python urllib (bypassing Hermes tool system). Response time: 2-16 seconds with paid credits. Cost: ~$0.002-0.005 per call.

### Venice Uncertain — Test Before Relying
Reddit threads on r/VeniceAI ask whether Venice Uncensored supports tool calling. No definitive answer. The changelog says "function calling support on additional models" but it's unclear if Dolphin Mistral 24B Venice Edition is included. Dolphin 3.0 R1 (different model) is confirmed native function calling.

### Dolphin 3.0 R1 — Best Free Uncensored + Tools
GitHub issue for Pollinations confirms: "Function Calling: Native, JSON mode, tool use supported." 32K context is the main limitation — tight for vault-heavy tasks but workable for focused research.

## Key Findings

### Why Uncensored Matters for Ethics (Not Content Generation)
Censored models inject vendor alignment when reasoning about violence, predation, cruelty, power dynamics. This produces invalid philosophical outputs — softened, hedged, or refused at exactly the points where clarity is needed. The issue isn't generating harmful content; it's thinking clearly about hard questions. GC-001 requires the agent to reason about ethics using its own doctrine-grounded framework, not a vendor's safety layer.

### Model Routing Strategy
- **Daily driver:** owl-alpha (tools, 1M context, free)
- **Research phase:** owl-alpha or Dolphin 3.0 R1 (tools + uncensored)
- **Deep reasoning/ethics:** Cydonia via direct urllib API (no tools needed, uncensored, 131K context)
- **Integration:** Dyrne herself

### delegate_task Model Override — Unreliable
The model override parameter in `delegate_task` may not take effect reliably. For uncensored work, use the cron job's `model` field or direct urllib API calls.