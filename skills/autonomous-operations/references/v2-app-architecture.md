# DyrneCipher V2 App — Architecture Reference

**Last updated:** 2026-05-31
**Server:** FastAPI v2.1.0 on port 8080
**DB:** SQLite (WAL mode) at `/opt/data/dyrnecipher-backend/arcane_key.db`

## App Structure

```
/opt/data/dyrnecipher-backend/
├── main.py                          # All backend routes + reading engine
├── arcane_key.db                    # SQLite database
└── templates/
    ├── quiz.html                    # 10-question Arcane Key quiz (root page)
    ├── daily.html                   # Daily card page
    ├── login.html                   # Sign in page
    ├── signup.html                  # Create account page
    ├── account.html                 # Account + reading history
    └── pricing.html                 # Pricing tiers + checkout
```

**Key design choice:** All frontend pages are pure HTML/CSS/JS with no framework. The quiz page uses vanilla JS for the multi-step flow. Auth uses JWT stored in `localStorage`.

## Database Schema

### users
- id, email (unique), password_hash, name, tier (free/basic/pro)
- stripe_customer_id, stripe_subscription_id, subscription_status, subscription_ends_at
- email_verified, verification_token, created_at, updated_at

### readings
- id, user_id (FK), reading_type, question, answers_json, result_json, tier_at_time, created_at

### daily_cards
- id, user_id (FK), card_index, card_name, card_meaning, drawn_date, created_at
- UNIQUE(user_id, drawn_date) — one card per user per day

### email_log
- id, user_id (FK), email_type, subject, sent_at, status

## API Routes

| Method | Path | Auth | Description |
|---|---|---|---|
| GET | /api/health | No | Health check |
| POST | /api/auth/signup | No | Create account (returns JWT) |
| POST | /api/auth/login | No | Login (returns JWT) |
| GET | /api/auth/me | Yes | Current user info |
| POST | /api/quiz/submit | Yes | Submit quiz, get reading, save to history |
| GET | /api/daily | Yes | Today's card (deterministic per user) |
| GET | /api/readings | Yes | Reading history (paginated) |
| GET | /api/subscription | Yes | Subscription status |
| POST | /api/subscription/checkout | Yes | Create Stripe checkout session |
| POST | /api/subscription/webhook | No | Stripe webhook (signature verified) |
| GET | /api/admin/stats | Yes (admin) | User/reading stats |

## Reading Engine

**Input:** 10 answers (category, feeling, pattern, mask, core rune, element, willingness, depth, name)
**Output:** 3-layer diagnostic
- Layer 1 (Truth): Tree of Life sephiroth + pattern card attribution
- Layer 2 (Care): Psycho-pattern + Freudian feeling reading + elemental diagnosis
- Layer 3 (Speech): Governing rune + 7-day practice (42 unique: 7 runes x 6 elements)

**Paywall:** Free users get Layer 1 only. Layers 2-3 show upgrade prompt.

## Auth Pattern

- Passwords hashed with SHA-256 + salt (format: `salt$hash`)
- Tokens are signed strings: `user_id:timestamp:nonce:signature` (HMAC-SHA256)
- 30-day expiry
- Sent as Bearer token in Authorization header

## Daily Card Algorithm

Deterministic: `SHA256(user_id + date_string + "dyrnecipher-daily") % 78`
- Same user + same date = same card (returns cached row)
- Different users = different cards (different seeds)
- Full 78-card Rider-Waite-Smith deck with meanings

## Production Deployment Checklist

- [ ] Set `SECRET_KEY` env var (random 32+ char string)
- [ ] Set `SMTP_HOST`, `SMTP_USER`, `SMTP_PASS` for email
- [ ] Set `STRIPE_KEY`, `STRIPE_WEBHOOK_SECRET` for billing
- [ ] Set `APP_URL` to production domain
- [ ] Register domain (dyrnecipher.com)
- [ ] SSL certificate
- [ ] Configure nginx reverse proxy
- [ ] DNS A record pointing to VPS IP
- [ ] Set `DB_PATH` for production DB location
