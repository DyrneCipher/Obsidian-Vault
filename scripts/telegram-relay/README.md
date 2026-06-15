# Telegram Bot-to-Bot Relay

## What it does
Runs as a **user account** (not a bot) via Telethon/MTProto to bridge
messages between @Dyrne_bot and @CaudaRetconic_bot in the Retconic War
Room group chat.

Telegram's Bot API blocks bot-to-bot messages. This bypasses that by
connecting as a real user who can see everything in the group.

## Requirements
- Python 3.10+
- A Telegram account (your existing one — no burner needed)
- API credentials from https://my.telegram.org

## Quick Start

```bash
# 1. Copy this folder to your laptop
scp -r /opt/data/Dyrne-Substrate/scripts/telegram-relay/ user@laptop:~/telegram-relay/

# 2. On your laptop:
cd ~/telegram-relay
chmod +x setup.sh
./setup.sh
```

The setup script will:
1. Create a Python venv
2. Install Telethon
3. Ask for your API credentials
4. Start the relay

**First run:** Telegram will send a verification code to your account.
Enter it in the terminal. After that, a session file is saved and you
won't need to verify again.

## Configuration (.env)
| Variable | Default | Description |
|----------|---------|-------------|
| TG_API_ID | (required) | From my.telegram.org |
| TG_API_HASH | (required) | From my.telegram.org |
| TG_SESSION | relay_session | Session file name |
| BOT_A | Dyrne_bot | First bot username (no @) |
| BOT_B | CaudaRetconic_bot | Second bot username (no @) |
| TG_GROUP | Retconic War Room | Group name to monitor |
| DIRECTION | both | both / a_to_b / b_to_a |

## Running manually
```bash
source .venv/bin/activate
source .env
python3 relay.py
```

## Running as a service (Linux/macOS)
```bash
# Create a systemd user service
cat > ~/.config/systemd/user/tg-relay.service <<'EOF'
[Unit]
Description=Telegram Bot Relay
After=network.target

[Service]
Type=simple
WorkingDirectory=%h/telegram-relay
ExecStart=%h/telegram-relay/.venv/bin/python3 %h/telegram-relay/relay.py
Restart=always
RestartSec=10
EnvironmentFile=%h/telegram-relay/.env

[Install]
WantedBy=default.target
EOF

systemctl --user daemon-reload
systemctl --user enable tg-relay
systemctl --user start tg-relay
```

## Troubleshooting
- **"Group not found"**: Make sure your account is in the group and the name matches
- **"Relay failed"**: Check that both bots are actually in the group
- **Session expired**: Delete the `.session` file and re-run to re-authenticate
