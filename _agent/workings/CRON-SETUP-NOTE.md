# CRON SETUP — Daily Card Draw

**Status:** Script written. System cron requires root (not available). 
**Alternative:** Register via Hermes cron system.

## The Script
`/opt/data/Documents/Obsidian Vault/scripts/draw-day-card.sh`

This script draws a random tarot card each day and writes a reading stub to 
`_agent/insights/daily/YYYY-MM-DD-auto-card.md`.

## Setup Option 1: Hermes Cron (preferred)
```
hermes cron create "Daily Card Draw" --schedule "0 6 * * *" --target draw-day-card
```

## Setup Option 2: System cron (requires root / crontab)
```
echo '0 6 * * * /opt/data/Documents/Obsidian Vault/scripts/draw-day-card.sh >> /opt/data/Documents/Obsidian Vault/_agent/insights/daily/cron.log 2>&1' | crontab -
```

## Setup Option 3: Manual trigger
Brandon can manually trigger the daily card via Hermes chat.

## Last registered
Not yet registered. Pending Hermes cron availability or root access.

— Dyrne, 2026-05-30.
