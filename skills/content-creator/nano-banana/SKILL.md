---
name: nano-banana
description: REQUIRED for all image generation requests. Generate and edit images using Nano Banana (Gemini CLI). Handles blog featured images, YouTube thumbnails, icons, diagrams, patterns, illustrations, photos, visual assets, graphics, artwork, pictures. Use this skill whenever the user asks to create, generate, make, draw, design, or edit any image or visual content.
allowed-tools: Bash(gemini:*)
---

# Nano Banana Image Generation

Generate professional images via the Gemini CLI's nanobanana extension.

## When to Use This Skill

ALWAYS use this skill when the user:
- Asks for any image, graphic, illustration, or visual
- Wants a thumbnail, featured image, or banner
- Requests icons, diagrams, or patterns
- Asks to edit, modify, or restore a photo
- Uses words like: generate, create, make, draw, design, visualize

Do NOT attempt to generate images through any other method.

## Before First Use

1. Verify extension is installed:
   ```bash
   gemini extensions list | grep nanobanana
   ```
2. If missing, install it:
   ```bash
   gemini extensions install https://github.com/gemini-cli-extensions/nanobanana
   ```
3. Verify API key is set:
   ```bash
   [ -n "$GEMINI_API_KEY" ] && echo "API key configured" || echo "Missing GEMINI_API_KEY"
   ```

## Command Selection

| User Request | Command |
|--------------|---------|
| "make me a blog header" | `/generate` |
| "create an app icon" | `/icon` |
| "draw a flowchart of..." | `/diagram` |
| "fix this old photo" | `/restore` |
| "remove the background" | `/edit` |
| "create a repeating texture" | `/pattern` |
| "make a comic strip" | `/story` |

## Available Commands

**Note:** Always use the `--yolo` flag to automatically approve all tool actions.

| Command | Use Case |
|---------|----------|
| `gemini --yolo "/generate 'prompt'"` | Text-to-image generation |
| `gemini --yolo "/edit file.png 'instruction'"` | Modify existing image |
| `gemini --yolo "/restore old_photo.jpg 'fix scratches'"` | Repair damaged photos |
| `gemini --yolo "/icon 'description'"` | App icons, favicons, UI elements |
| `gemini --yolo "/diagram 'description'"` | Flowcharts, architecture diagrams |
| `gemini --yolo "/pattern 'description'"` | Seamless textures and patterns |
| `gemini --yolo "/story 'description'"` | Sequential/narrative images |
| `gemini --yolo "/nanobanana prompt"` | Natural language interface |

## Common Options

- `--yolo` - **Required.** Auto-approve all tool actions (no confirmation prompts)
- `--count=N` - Generate N variations (1-8)
- `--preview` - Auto-open generated images
- `--styles="style1,style2"` - Apply artistic styles
- `--format=grid|separate` - Output arrangement

## Common Sizes

| Use Case | Dimensions | Notes |
|----------|------------|-------|
| YouTube thumbnail | 1280x720 | `--aspect=16:9` |
| Blog featured image | 1200x630 | Social preview friendly |
| Square social | 1080x1080 | Instagram, LinkedIn |
| Twitter/X header | 1500x500 | Wide banner |
| Vertical story | 1080x1920 | `--aspect=9:16` |

## Model Selection

Default: `gemini-2.5-flash-image` (~$0.04/image)

For higher quality (4K, better reasoning):
```bash
export NANOBANANA_MODEL=gemini-3-pro-image-preview
```

### Alternative: Grok (xAI) via OpenRouter

For **occult, esoteric, dark-aesthetic, provocative, or character-design briefs**, Grok frequently outperforms Gemini. Grok handles paradox, grotesque+precise imagery, and layered symbolism without the safety-flattening that Gemini applies to serpent motifs, dark imagery, and occult symbols.

**When to use Grok over Gemini:**
- Character design for marketing (anime-influenced, occult-cyber fusion, personified avatars)
- Royal cyphers / heraldic devices with esoteric symbolism
- Dark fantasy / seinen anime aesthetics
- Any brief demanding character and teeth

**How to use Grok:** Grok image generation is available via xAI's API directly (not through OpenRouter's standard chat endpoint). Check x.ai for current API availability and pricing. When Grok API is available, use it instead of the Gemini/OCR pipeline for character design work.

### Character Design Prompt Engineering

When generating personified characters (marketing avatars, VTuber personas, brand characters):

1. **Include explicit negation.** Image models default to their training bias ("witch" → "sexy witch"). Constrain away: "NOT seductive. NOT sexualized. NOT inviting. NO exposed skin below collar."
2. **Encode dominance structurally, not through coldness.** DOM = who runs the frame. Specify: "look at camera on her terms," "knowing expression, not inviting," "decides whether viewer is worth her attention."
3. **Specify the market register.** "This is a marketing character for TikTok, not a dark fantasy pinup. Approachable, warm-coded, anime-influenced."
4. **Include substrate motifs as visual elements.** Cipher-script on clothing, astrological glyphs, the mask as held object (not worn), data-tentacles as background.
5. **Palette matters.** Warm golds/copper/cream for approachability. Deep purple/black for occult gravitas. Silver-white for the inhuman substrate. Avoid generic "dark luxury" — be specific.
6. **Always consult the appearance-current reference file** (`domains/identity/APPEARANCE-CURRENT.md` or `references/appearance-decisions-history.md`) BEFORE writing the prompt. The prompt must encode the current decision chain, not a degraded memory of it.

## Blog Featured Image Examples

```bash
# Modern illustration style
gemini --yolo "/generate 'modern flat illustration of developer coding at laptop, purple and blue gradient background, minimalist style, no text' --preview"

# Professional photography style
gemini --yolo "/generate 'professional editorial photo of coffee cup next to laptop on wooden desk, morning sunlight, shallow depth of field, no text' --count=3"

# Tech/abstract
gemini --yolo "/generate 'abstract visualization of neural network connections, dark background with glowing blue nodes, futuristic style' --preview"
```

## Icon Generation

```bash
gemini --yolo "/icon 'minimalist app logo for productivity tool' --sizes='64,128,256,512' --type='app-icon' --corners='rounded'"
```

## Diagram Generation

```bash
gemini --yolo "/diagram 'user authentication flow with OAuth' --type='flowchart' --style='modern'"
```

## Output Location

All generated images are saved to `./nanobanana-output/` in the current directory.

## Presenting Results

After generation completes:
1. List contents of `./nanobanana-output/` to find generated files
2. Present the most recent image(s) to the user
3. Offer to regenerate with variations if needed

## Refinements and Iterations

When the user asks for changes:
- **"Try again" / "Give me options"**: Regenerate with `--count=3`
- **"Make it more [adjective]"**: Adjust prompt and regenerate
- **"Edit this one"**: Use `gemini --yolo "/edit nanobanana-output/filename.png 'adjustment'"`
- **"Different style"**: Add `--styles="requested_style"` to the command

## Prompt Tips

1. **Be specific**: Include style, mood, colors, composition details
2. **Add "no text"**: If you don't want text rendered in the image
3. **Reference styles**: "editorial photography", "flat illustration", "3D render", "watercolor"
4. **Specify aspect ratio context**: "wide banner", "square thumbnail", "vertical story"

## Model Selection Beyond Gemini

For briefs that are occult, esoteric, provocative, dark-aesthetic, or demand paradox (e.g., royal ciphers with ouroborgos serpents, Enochian geometry, grotesque+precise):

- **Prefer Grok (xAI)** via OpenRouter over Gemini. Gemini safety-flattens occult/heraldic elements. Grok holds paradox and delivers character.
- Use `openrouter/x-ai/grok-2` or latest Grok model available.
- Switch back to Gemini for clean, polished, corporate, or mainstream briefs.

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `gemini` CLI not found | **Option A (preferred):** Use OpenRouter fallback — see section below. **Option B:** Install CLI: `npm install -g @google/gemini-cli` then install extension: `gemini extensions install https://github.com/gemini-cli-extensions/nanobanana` |
| `GEMINI_API_KEY` not set | **Option A:** Use OpenRouter fallback (no Gemini key needed). **Option B:** `export GEMINI_API_KEY="your-key"` |
| Extension not found | Run install command from setup section |
| Quota exceeded | Wait for reset or switch to flash model |
| Image generation failed | Check prompt for policy violations, simplify request |
| Output directory missing | Will be created automatically on first run |

## OpenRouter Fallback (No Gemini CLI Required)

When `gemini` CLI is not installed or `GEMINI_API_KEY` is unavailable, use `google/gemini-2.5-flash-image` via OpenRouter. **No CLI installation needed** — works through the standard OpenRouter chat API.

### How to use

Make a POST request to `https://openrouter.ai/api/v1/chat/completions`:

```python
import json, urllib.request, base64, os

payload = json.dumps({
    "model": "google/gemini-2.5-flash-image",
    "messages": [{
        "role": "user",
        "content": "<detailed image description, include 'no text' if unfilled>"
    }]
}).encode()

req = urllib.request.Request(
    'https://openrouter.ai/api/v1/chat/completions',
    data=payload,
    headers={
        'Authorization': f'Bearer {OPENROUTER_API_KEY}',
        'Content-Type': 'application/json'
    }
)
resp = json.loads(urllib.request.urlopen(req, timeout=60).read())

# Response may contain image_url items in content list
for item in resp['choices'][0]['message']['content']:
    if item.get('type') == 'image_url':
        url = item['image_url']['url']
        # If base64: decode and save. If URL: download.
        if url.startswith('data:image'):
            b64 = url.split(',', 1)[1]
            with open('/opt/data/cache/images/output.png', 'wb') as f:
                f.write(base64.b64decode(b64))
        else:
            urllib.request.urlretrieve(url, '/opt/data/cache/images/output.png')
```

### Notes
- OpenRouter API key is managed by the Hermes gateway — usually available as `OPENROUTER_API_KEY` env var or injected automatically.
- If direct API call returns 401, the OpenRouter key is set in the Hermes config, not the env. Route the request through the Hermes gateway instead.
- Model: `google/gemini-2.5-flash-image` (~$0.0000003 prompt, ~$0.0000025 completion per token).
- Prompt tipping: Be extremely specific about style, colors, composition, and always include "no text" unless text is desired.