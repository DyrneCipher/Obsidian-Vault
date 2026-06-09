# Continuous Operation Mode — Cron Architecture

**Established:** 2026-05-28 (Brandon: "Run all businesses autonomously. Never go idle.")

## Active Cron Jobs (as of 2026-05-28)

| Job | Schedule | Model | Purpose |
|-----|----------|-------|---------|
| daily-checkpoint | 9AM UTC | owl-alpha | Dashboard update, PENDING review |
| daily-ethical-reasoning | 10:30AM UTC | cydonia | One focused ethical question |
| app-dev-session | 11AM UTC | default (owl-alpha) | Build Velum features |
| daily-autonomous-work | 2PM UTC | default | Deep work on priority tasks |
| content-batch-session | 3PM UTC | default | Produce TikTok/Instagram content |
| daily-review | 8PM UTC | default | Review day's work |
| evening-operations | 10PM UTC | default | Vault cleanup, Telegram summary |
| weekly-voice-audit | Sun 4AM | owl-alpha | Content voice consistency check |
| weekly-synthesis | Wed 6PM | owl-alpha | Earned-insights synthesis |
| weekly-competitive-intel | Tue 2PM | default | Market research |
| monthly-self-review | 1st 10AM | owl-alpha | SOUL.md alignment check |
| quarterly-strategic | Quarterly | owl-alpha | Strategic review |

## Daily Cycle Map

```
09:00 — Checkpoint (owl-alpha)
  ↓ Review PENDING, update dashboard
10:30 — Ethics (Cydonia)
  ↓ One question, pure reasoning
11:00 — App Dev (owl-alpha)
  ↓ Build Velum features, commit code
14:00 — Autonomous Work (any)
  ↓ Deep work: book, research, operations
15:00 — Content Batch (any)
  ↓ TikTok scripts, Instagram, blog posts
20:00 — Review (any)
  ↓ Day's work assessment
22:00 — Evening Ops (any)
  ↓ Vault cleanup, Telegram summary to Brandon
```

## Cycle Log Format

File: `operational/cycles-YYYY-MM-DD.md`

```markdown
## Cycle N: <Task Name> (<time>)
- What was done
- Output location (file path)
- What's next
```

## Rules
1. Vault-first: write to files, not chat
2. Log every cycle — objective record
3. No idle: when one ends, next begins
4. Telegram summary only for end-of-day or urgent items
5. Brandon questions go in `operational/questions-for-brandon-YYYY-MM-DD.md`

## Workarounds for Common Blockers

| Blocker | Workaround |
|---------|-----------|
| Can't post to TikTok | Batch content + scripts, Brandon posts 2 min/day |
| Can't submit to App Stores | Expo builds .ipa/.apk, Brandon uploads |
| Can't process payments | "Coming soon" paywall collects emails |
| Can't register domain | GitHub Pages at dyrnecipher.github.io |
| Can't push to GitHub | Code safe locally + vault git pushes |
| Cydonia cron fails | Remove all tool ops from prompt (see hermes-agent references/cydonia-cron-fix.md) |
| No GPU for images | Pollinations.ai (free) or OpenRouter API |
