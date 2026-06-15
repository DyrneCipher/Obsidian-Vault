#!/bin/bash
# ── Telegram Bot Relay — Setup ─────────────────────────────────
# Run this on your laptop to set up the relay.

set -euo pipefail

echo ""
echo "╔══════════════════════════════════════════════════╗"
echo "║  Telegram Bot Relay — Setup                     ║"
echo "╚══════════════════════════════════════════════════╝"
echo ""

# Check Python
if ! command -v python3 &>/dev/null; then
    echo "❌ Python 3 not found. Install it first."
    exit 1
fi

# Create venv
echo "→ Creating virtual environment..."
python3 -m venv .venv
source .venv/bin/activate

# Install telethon
echo "→ Installing Telethon..."
pip install telethon

# Get credentials
echo ""
echo "→ You need Telegram API credentials."
echo "  1. Open https://my.telegram.org in your browser"
echo "  2. Log in with your existing Telegram account"
echo "  3. Click 'API development tools'"
echo "  4. Create an app (any name, any URL)"
echo "  5. Copy the api_id and api_hash"
echo ""

read -p "  api_id: " API_ID
read -p "  api_hash: " API_HASH

# Write .env
cat > .env <<EOF
TG_API_ID=${API_ID}
TG_API_HASH=${API_HASH}
TG_SESSION=relay_session
BOT_A=Dyrne_bot
BOT_B=CaudaRetconic_bot
TG_GROUP=Retconic War Room
DIRECTION=both
EOF

echo ""
echo "→ .env written."
echo ""
echo "→ Starting relay (first run will ask for phone + verification code)..."
echo ""

# Run
source .env 2>/dev/null || export $(grep -v '^#' .env | xargs)
python3 relay.py
