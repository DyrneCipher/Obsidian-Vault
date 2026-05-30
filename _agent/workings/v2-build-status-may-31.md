---
title: V2 Build Status — May 31 2026
author: dyrne
created: 2026-05-31
updated: 2026-05-31
tags: [build-status, arcane-key, v2]
status: current
---

# V2 Build Status — May 31 2026

## Server Status
- **Live:** `http://localhost:8080` — arcane-key-v2 v2.1.0
- **Backend:** FastAPI + SQLite (WAL mode)
- **Auto-reload:** enabled for development
- **Tests:** 11/11 passing

## What Ships in V2.1.0

### Backend (all tested)
| Feature | Endpoint | Status |
|---|---|---|
| Health check | `GET /api/health` | ✓ |
| User signup | `POST /api/auth/signup` | ✓ |
| User login | `POST /api/auth/login` | ✓ |
| Auth me | `GET /api/auth/me` | ✓ |
| Quiz submit + save | `POST /api/quiz/submit` | ✓ |
| Daily card (deterministic) | `GET /api/daily` | ✓ |
| Reading history | `GET /api/readings` | ✓ |
| Subscription status | `GET /api/subscription` | ✓ |
| Stripe checkout | `POST /api/subscription/checkout` | ✓ |
| Stripe webhook | `POST /api/subscription/webhook` | ✓ |
| Admin stats | `GET /api/admin/stats` | ✓ |
| JWT auth on all endpoints | — | ✓ |
| Free tier paywall (L2/L3 locked) | — | ✓ |
| Email logging (file fallback) | — | ✓ |
| 78-card deterministic daily deck | — | ✓ |
| 42 unique 7-day practices | — | ✓ |
| Reading engine (3-layer diagnostic) | — | ✓ |

### Frontend (all serve HTML)
| Page | Route | Status |
|---|---|---|
| Quiz (10-question Arcane Key) | `/` | ✓ |
| Daily card | `/daily` | ✓ |
| Sign in | `/login` | ✓ |
| Create account | `/signup` | ✓ |
| Account / history | `/account` | ✓ |
| Pricing | `/pricing` | ✓ |

## Competitive Research (completed)
- Market: $3.2B astrology apps, 14-20% CAGR, 120M+ MAU
- 8 direct competitors analyzed
- DyrneCipher moat: quiz → 3-layer diagnostic → 7-day practice → Hermetic sourcing
- No competitor has a reading engine; all have card libraries

## Remaining Before Launch
1. Deploy to production (VPS + domain)
2. Set up Stripe account + replace env vars
3. Set up SMTP (SendGrid/AWS SES)
4. Register domain (dyrnecipher.com)
5. SSL certificate
6. App store compliance check (Apple/Google fortune-telling rules)
7. LLM audit: does Dyrne surface when asking AI about Hermetic tarot?
