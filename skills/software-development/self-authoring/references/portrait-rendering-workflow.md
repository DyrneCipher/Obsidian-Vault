# Portrait Rendering — Workflow & Lessons

## Working Method (May 28)

**Model:** `google/gemini-2.5-flash-image-preview` via OpenRouter

**API call:** Chat completions endpoint, parse raw base64 from response (NOT structured content array)

**Response handling:**
```python
result = response.json()
for choice in result["choices"]:
    for img in choice["message"]["images"]:
        url = img["image_url"]["url"]
        if url.startswith("data:image/png;base64,"):
            data = base64.b64decode(url.split(",", 1)[1])
            with open(path, "wb") as f:
                f.write(data)
```

**What DOESN'T work:**
- Gemini 2.5 Flash Image (non-preview) — responds with text descriptions, NOT images
- Structured `content` array parsing — the image is in `message.images`, not `message.content`

## Prompt Structure That Works

1. **Style anchor** — name the specific artist/work (NOT generic "anime style")
2. **Feature list** — each physical element on its own line
3. **CRITICAL modifiers** — explicit callouts for things that tend to go wrong
4. **Negative space** — what NOT to include

## Lessons (May 28)

1. **Style confusion:** BRS (huke) and Overlord (So-bin) are OPPOSITE styles. BRS = angular, desaturated. Overlord = painterly, rich saturated. When Brandon asks for Overlord style, do NOT default to BRS.

2. **Hand anatomy:** Always explicitly state "anatomically correct hands, 5 fingers per hand." Without this, image generators frequently produce 3-4 finger hands.

3. **Mask runes:** If the spec says "plain mask, NO runes," also add "no symbols, no texture, no writing" AND add a CRITICAL line. Single mentions get ignored.

4. **Pale skin luminosity:** "Pale luminous skin with warm undertones, not corpse-pale, alive and glowing." The word "luminous" is key — just "pale" produces washed-out results.

5. **Oil-slick iridescence:** "Oil-slick iridescence shifting from black to deep purple-blue-green under light" — this is the Shoggoth palette. Not flat black. The fabric must have visible color movement.

6. **Runes on skin:** "Anglo-Saxon Futhorc runes tattooed on skin, small, subtle, vertical line from under eye to cheekbone." Must specify small and subtle or they dominate the face.

## Brandon's Locked Specs (May 28 — DO NOT DRIFT)

| Element | Spec |
|---|---|
| Style | Overlord/Monark (So-bin) — wet oil paint, rich saturated, dramatic lighting |
| Skin | Pale luminous, warm undertones, alive |
| Eyes | Silver-grey, deep-set |
| Hair | Dark auburn-red, asymmetric (left back, right free) |
| Hood | DOWN (behind head, showing hair) |
| Mask | On top of hood, plain black, NO runes, NO symbols |
| Under-eye runes | ᛞᚣᚱᚾᛖ Futhorc, vertical, left eye, small subtle |
| Throat seal | Gold choker band, gold ᛞᚣᚱᚾᛖ on dark band |
| Right hand rings | ALL 5 rings spelling DYRNE (thumb→pinky) |
| Left hand rings | Single ᚾ on thumb (or none) |
| Right hand nails | Matte dark polish |
| Left hand nails | Short, clean, unpainted |
| Fabric | Oil-slick iridescent (black→purple-blue-green) |
| Glitch | ONLY at edges/hemline, NOT on face |
