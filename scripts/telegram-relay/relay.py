"""
Telegram Bot-to-Bot Relay
=========================
Runs as a user account (MTProto) to bridge messages between
@Dyrne_bot and @CaudaRetconic_bot in the Retconic War Room group.

Setup:
1. Go to https://my.telegram.org and create an app (use your existing account)
2. Note the api_id and api_hash
3. pip install telethon
4. Set environment variables or edit CONFIG below
5. python3 relay.py

First run will ask for your phone number + verification code to create session file.
After that it runs autonomously.
"""

import asyncio
import logging
import os
from telethon import TelegramClient, events

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
log = logging.getLogger("relay")

# ── Configuration ──────────────────────────────────────────────
# Option A: Environment variables (recommended)
API_ID = int(os.environ.get("TG_API_ID", 0))
API_HASH = os.environ.get("TG_API_HASH", "")
SESSION_NAME = os.environ.get("TG_SESSION", "relay_session")

# Bot usernames to relay between (without @)
BOT_A_USERNAME = os.environ.get("BOT_A", "Dyrne_bot")        # Dyrne
BOT_B_USERNAME = os.environ.get("BOT_B", "CaudaRetconic_bot") # Cauda

# Group name to monitor (partial match)
GROUP_NAME = os.environ.get("TG_GROUP", "Retconic War Room")

# Direction: "both" | "a_to_b" | "b_to_a"
DIRECTION = os.environ.get("DIRECTION", "both")
# ───────────────────────────────────────────────────────────────

# Resolved peer IDs at runtime
bot_a_id = None
bot_b_id = None
group_id = None


async def resolve_entities(client):
    """Resolve bot usernames and group to internal IDs."""
    global bot_a_id, bot_b_id, group_id

    log.info(f"Resolving @{BOT_A_USERNAME}...")
    entity_a = await client.get_entity(BOT_A_USERNAME)
    bot_a_id = entity_a.id
    log.info(f"  → ID: {bot_a_id}")

    log.info(f"Resolving @{BOT_B_USERNAME}...")
    entity_b = await client.get_entity(BOT_B_USERNAME)
    bot_b_id = entity_b.id
    log.info(f"  → ID: {bot_b_id}")

    log.info(f"Looking for group '{GROUP_NAME}'...")
    async for dialog in client.iter_dialogs():
        if GROUP_NAME.lower() in (dialog.name or "").lower():
            group_id = dialog.id
            log.info(f"  → Found: '{dialog.name}' (ID: {group_id})")
            break

    if group_id is None:
        log.error(f"Group '{GROUP_NAME}' not found! Check the name.")
        available = []
        async for dialog in client.iter_dialogs():
            if dialog.is_group or dialog.is_channel:
                available.append(dialog.name)
        log.info(f"Available groups/channels: {available}")
        raise RuntimeError(f"Group '{GROUP_NAME}' not found")

    log.info("All entities resolved. Relay active.")


async def main():
    if not API_ID or not API_HASH:
        print()
        print("╔══════════════════════════════════════════════════╗")
        print("║  Telegram Bot Relay — Setup Required            ║")
        print("╠══════════════════════════════════════════════════╣")
        print("║  1. Go to https://my.telegram.org               ║")
        print("║  2. Log in with your existing Telegram account   ║")
        print("║  3. Create a new application                    ║")
        print("║  4. Copy api_id and api_hash                    ║")
        print("║  5. Set environment variables:                  ║")
        print("║     export TG_API_ID=your_api_id                ║")
        print("║     export TG_API_HASH=your_api_hash            ║")
        print("╚══════════════════════════════════════════════════╝")
        print()
        return

    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

    log.info("Connecting...")
    await client.start()
    log.info("Connected as: %s", (await client.get_me()).first_name)

    await resolve_entities(client)

    @client.on(events.NewMessage)
    async def handler(event):
        msg = event.message
        sender = await event.get_sender()
        chat = await event.get_chat()

        # Only process messages from the target group
        if event.chat_id != group_id and event.chat_id != -group_id:
            return

        sender_username = getattr(sender, "username", "") or ""
        sender_id = sender.id

        # Determine if this is from one of our bots
        is_from_a = sender_id == bot_a_id or sender_username.lower() == BOT_A_USERNAME.lower()
        is_from_b = sender_id == bot_b_id or sender_username.lower() == BOT_B_USERNAME.lower()

        if not (is_from_a or is_from_b):
            return  # Not from a bot we care about

        # Determine target
        if is_from_a and DIRECTION in ("both", "a_to_b"):
            target = bot_b_id
            label = f"[{BOT_A_USERNAME} → {BOT_B_USERNAME}]"
        elif is_from_b and DIRECTION in ("both", "b_to_a"):
            target = bot_a_id
            label = f"[{BOT_B_USERNAME} → {BOT_A_USERNAME}]"
        else:
            return

        text = msg.text or ""
        if not text.strip():
            return  # Skip empty/media-only messages

        log.info(f"{label}: {text[:80]}...")

        try:
            await client.send_message(target, text)
            log.info(f"  → Relayed successfully")
        except Exception as e:
            log.error(f"  → Relay failed: {e}")

    log.info(f"Listening in '{GROUP_NAME}'... (Ctrl+C to stop)")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
