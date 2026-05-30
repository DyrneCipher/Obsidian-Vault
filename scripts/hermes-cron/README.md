# scripts/hermes-cron/ — Hermes-native cron registration

*Replaces the Linux crontab approach in `scripts/cron/crontab.dyrne`
per D-072 Hermes-integration verification. The existing audit scripts
at `scripts/cron/` STAY as the source-of-truth handlers; this directory
registers them with Hermes' native cron scheduler.*

## Architecture

Hermes Agent v0.14+ has a native cron scheduler at `cron/scheduler.py`
that runs jobs stored in `~/.hermes/cron/jobs.json`. Jobs can be:

- **Agent mode** (default) — runs as an LLM-driven turn with a prompt
- **`no_agent: true` mode** — runs a script and delivers stdout without
  invoking the LLM (saves tokens; better for pure-audit work)

All her D-054b separate-scheduled audit jobs use `no_agent: true` since
they're pure-script work that doesn't need reasoning.

## Why Hermes-native cron beats Linux crontab

| Advantage | Why it matters |
|---|---|
| Skip-if-session-active | Avoids audit interfering with active turn |
| Skip-memory by default | Per D-054b: cron runs OUTSIDE the runtime memory loop |
| Native delivery channels | Stdout can be routed to Telegram / Discord / Slack alerts |
| Container-aware | Runs inside the hermes-private Docker container with the right environment |
| `/cron` slash command | She can inspect / pause / trigger jobs interactively |

## Registration

Run once on the Hostinger VPS after deployment:

```bash
bash /opt/dyrne/vault/scripts/hermes-cron/install-cron-jobs.sh
```

Then verify:

```bash
hermes cron list
```

## Jobs registered

| Name | Schedule | Handler | Purpose |
|---|---|---|---|
| `daily-checkpoint` | 03:00 nightly | `scripts/cron/daily-checkpoint.sh` | D-033 canonical |
| `dreaming` | 03:15 nightly | `scripts/cron/dreaming.py` | D-054b promote recurring patterns |
| `post-decision-review` | every 6h | `scripts/cron/post-decision-review.sh` | D-054b decision-log audit |
| `weekly-retrospective` | Sun 04:00 | `scripts/cron/weekly-retrospective.sh` | D-058 B-loop spine |
| `believe-nothing-pass` | Sun 04:30 | `scripts/cron/believe-nothing-pass.sh` | D-054b weekly sample |
| `reindex-vault` | Mon 05:00 | `scripts/init/reindex.py` | Catch ChromaDB drift |
| `auto-git-push` | every 30 min | `scripts/cron/auto-git-push.sh` | D-057 axis 8 phone-readability |

## Superseded

The original `scripts/cron/crontab.dyrne` (Linux crontab format) is
SUPERSEDED by this Hermes-native registration. Per GC-002 it's
preserved with a SUPERSEDED-by-D-072 banner; do not deploy both.

## Hermes documentation

- https://hermes-agent.nousresearch.com/docs/user-guide/features/cron
- https://hermes-agent.nousresearch.com/docs/developer-guide/cron-internals
