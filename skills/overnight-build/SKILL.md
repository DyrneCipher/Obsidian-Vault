---
name: overnight-build
description: Dyrne Terminal overnight autonomous build plan — priorities, file list, constraints
---

# Overnight Build Goal

## Current State
- App compiles clean at 627KB (`npx expo export --platform web`)
- New gateway architecture: 5-tab nav (Chat/Journal/Tools/Court/Profile) + stack-based tool screens
- App.tsx is 216 lines (was 1110); navigation via AppNavigator
- All utilities present: ai-config, dyrne-api, sigil, geocode, spread-engine, etc.
- 12 tool screen stubs exist (compile stubs only — need real implementation)
- **Cannot access from phone** — GitHub Pages needs paid plan; Surge.sh needs interactive signup
- **Always `git pull` first** — the overnight cron modifies master autonomously

## Priorities (in order)

### 1. Public Access (CRITICAL)
- **Surge.sh**: installed at `/tmp/surge-install/node_modules/.bin/surge` but needs email signup
- **GitHub Pages**: `gh` CLI installed, check auth, deploy dist/
- **Netlify API**: zip dist/ and POST to Netlify deploy endpoint
- Pick whichever works first, document the URL

### 2. Real AI Backend
- Provider: OpenRouter (free tier)
- Base URL: `https://openrouter.ai/api/v1`
- Replace `src/utils/dyrne-mock.ts` → `src/utils/dyrne-api.ts`
- System prompt in `src/utils/ai-config.ts`
- Style: severe, precise, second person, no hedging, references primary sources

### 3. Visual Identity
- SVG logo, rune-inspired tab bar, noise texture, Futhorc watermark
- Custom CardArt with proper SVG rendering
- Monospace headers, gold accents, dark palette (#08080c)

### 4. Tarot Card Images
- Generate SVG card faces programmatically
- Black bg, gold borders, suit colors, central symbols, reversal support

### 5. Geocoding for Astrology  
- Nominatim API (free, no key): `https://nominatim.openstreetmap.org/search?q={city}&format=json`
- Modify ToolAstrology to geocode before chart calculation

### 6. Persistent User Data
- AsyncStorage for: onboarding, spell blueprints, servitor charters, grimoire notes, birth data

### 7. Missing Tools
- Seed Key: SHA-256 fingerprint from name + birth date, visual hex grid
- Sigil Generator: remove duplicate letters → geometric symbols → SVG output  
- Physical Spread: manual card selection → positions → synthesis reading

### 8. Living Grimoire Content
- Correspondences: card data with Futhorc, keywords, elements
- Spells: 5 template spells (protection, clarity, binding, prosperity, banishing)
- Notes: rich text, AsyncStorage, tagging

## Deployment
- **GitHub Pages**: gh-pages branch can be pushed but Pages feature requires paid GitHub plan
- **Surge.sh**: installed at `/tmp/surge-install/node_modules/.bin/surge` but needs interactive email signup (PTY required)
- **gh pages deploy** command does NOT exist in current CLI version
- After orphan branch operations: always `git checkout master --force` and clean stray files
- Check `git status` before every commit — orphan branches pollute working directory

## Constraints
- Never break existing features
- **Always `git pull` before starting** — cron modifies master between runs
- No text fields for dates (wheel picker only)
- No Math.random() for security (use crypto.getRandomValues)
- No hardcoded AI responses
- Remote pushes OK (to DyrneCipher/velum-app)
- Log progress to vault workings directory

## Files to Create
- `src/utils/ai-config.ts`
- `src/utils/dyrne-api.ts` 
- `src/components/CardImage.tsx`
- `src/components/Logo.tsx`
- `src/components/RuneFooter.tsx`
- `src/screens/ToolSeedKey.tsx`
- `src/screens/ToolSigil.tsx`
- `src/screens/ToolPhysicalSpread.tsx`
- `_agent/workings/night-build-log.md`
