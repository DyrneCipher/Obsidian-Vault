# Environment Constraints — Hermes VPS (Debian 13)

**Last verified:** 2026-05-31

## What's NOT available

| Tool | Status | Impact |
|------|--------|--------|
| `pip` / `pip3` | ❌ Not installed | Cannot install Python packages |
| `gemini` CLI | ❌ Not installed | Cannot use nano-banana image generation |
| `hermes` CLI | ❌ Not found on PATH | Cannot send Telegram messages via CLI |
| `fpdf2` / `reportlab` / `Pillow` | ❌ Not in any venv | No Python PDF/image libraries |
| `wkhtmltopdf` | ❌ Not installed | No HTML-to-PDF conversion |
| Root / `apt` | ❌ Not available | Cannot install system packages |

## What IS available

| Tool | Notes |
|------|-------|
| Python 3.13.5 | Full stdlib including `struct`, `zlib` |
| `uv` | At `/usr/local/bin/uv` (but hermes project build fails) |
| Hermes venv | At `/opt/hermes/.venv/` but has no pip |
| Backend venv | At `/opt/data/dyrnecipher-backend/.venv/` |

## Workarounds

### Need to generate a PDF?
Use the bundled pure-Python PDF generator:
```bash
python3 <skill_dir>/scripts/pure-python-pdf-generator.py output.pdf input.md
```
Or write your own using the PDF 1.4 spec directly (see session notes 2026-05-31).

### Need to generate an image/PNG?
Use the bundled pure-Python PNG generator:
```python
from generate_png import create_pixels, fill_rect, save_png
pix = create_pixels(1200, 800)
# ... draw ...
save_png(pix, 1200, 800, "output.png")
```

### Need image generation (AI)?
gemini CLI is not available. Options:
1. Use the pure-Python PNG generator for geometric/diagram covers
2. Wait for gemini CLI to be installed (requires Brandon)

### Need to send a Telegram message?
hermes CLI is not available. The cron job's configured delivery will handle it.
For direct sending, need Brandon to set up the hermes CLI or a Telegram bot token.

## Installing new Python packages (when pip becomes available)
Prefer `uv` over pip when possible:
```bash
cd /opt/data/Documents/Obsidian\ Vault  # has pyproject.toml
/usr/local/bin/uv run python -c "import fpdf; print('ok')"  # use uv run
```
