# Image Generation — Environment Setup & Fallback Guide

## The Problem
The nano-banana skill assumes `gemini` CLI + `GEMINI_API_KEY` are available. On many VPS setups (including this one), they are NOT installed. Previous sessions may have had a different configuration.

## Before Attempting Image Generation

ALWAYS run this pre-flight check FIRST:

```bash
# Check if gemini CLI exists
command -v gemini 2>/dev/null && echo "GEMINI_CLI_OK" || echo "GEMINI_CLI_MISSING"

# Check if API key is set
[ -n "$GEMINI_API_KEY" ] && echo "GEMINI_KEY_OK" || echo "GEMINI_KEY_MISSING"
```

## If Gemini CLI is Missing: Use OpenRouter Fallback

### Option 1: Switch to an image-capable OpenRouter model
Request the user to switch to a model that supports image generation natively:
- `google/gemini-2.0-flash-exp-image-generation` (recommended)
- Other multimodal models that return images in chat responses

With these models, image generation happens through the normal chat response — no CLI needed. Just include a detailed image description in your response and the model generates it.

### Option 2: Install gemini CLI (if user has API key)
```bash
# Install gemini CLI
npm install -g @google/gemini-cli

# Set API key
export GEMINI_API_KEY="user-provided-key"

# Install nanobanana extension
gemini extensions install https://github.com/gemini-cli-extensions/nanobanana
```

### Option 3: Output prompt for external use
If neither option works, output the complete, self-sufficient prompt so the user can paste it into their own image generation tool.

## What NOT To Do
- Do NOT silently fail and pretend to generate
- Do NOT claim "image generation is not possible" as a permanent constraint — offer the fix
- Do NOT say "I cannot generate images" — say "gemini CLI is missing; here are the options"

## Delivering Images on Telegram
When an image IS generated, deliver it using: MEDIA:/absolute/path/to/image.png
