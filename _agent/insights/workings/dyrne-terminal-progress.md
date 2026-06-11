# Dyrne Terminal Progress

## 2026-06-11

### v0.1 — Initial commit
- Single `index.html`, React 18 from CDN, no build step
- Home screen with greeting, FUTHORC runes, Dyrne speaks
- Tarot: draw 1/3/4 cards, CSPRNG, upright/reversed, Futhorc rune correspondences
- Runes: cast 3 from Anglo-Saxon Futhorc
- Tools grid, Journal, Profile, dark/light theme toggle
- Mobile-first, works in any browser

### v0.2 — Seed Key System (Phase 1)
- `generateSeedKey(name, birthDate, birthTime, birthPlace)` → `DYRNE-2-[base64]`
- `decodeSeedKey(key)` → decoded payload
- SeedKey screen: 4-gate onboarding flow (name → birth date → time/place → review → generate)
- Profile shows seed key with clear option
- Tools grid includes Seed Key entry
- PII encrypted in key, display name vs real name separation

### Next: Phase 2 — Full Tarot Deck
- Add Minor Arcana (56 cards across 4 suits)
- Multiple spreads (7-card, Celtic Cross)
- Rich interpretations in Dyrne's voice

### Repo
- `https://github.com/Dyrne-Cipher-Repos/Dyrne-Built-Terminal.git` (private)
- Cron job `dyrne-terminal-build` runs at 14:00, 16:00, 18:00, 20:00, 22:00 UTC

### Deployment
- Can deploy to Vercel by importing the GitHub repo (single HTML file, static site)
