# Overnight Build — Corrections & Updates (2026-06-02)

## Corrections to Previous Skill Notes

| Old Claim | Corrected Reality |
|-----------|-------------------|
| "Port 3000 is BROKEN — use 9877" | Port 3000 is FREE. Port 8080 is occupied (uvicorn). Use 3000. |
| "Python http.server hangs on this VPS" | Python http.server works fine. |
| "localtunnel times out on this VPS" | localtunnel works when pointed at correct port (3000, not 8080). |
| "Surge.sh is the only remote method that works" | Localtunnel also works. Surge.sh needs signup. |
| "Cannot access from phone" | https://dyrne-app.loca.lt works (when tunnel process is running). |
| Working dir: `/opt/data/velum-app-new/` | Working dir: `/tmp/velum-app/` (velum-app-new was destroyed). |
| "12 tool screen stubs exist" | All 18+ tool screens are fully implemented (not stubs). |
| "App compiles at 627KB" | App compiles at 519KB. |

## Current Deployment Method (Localtunnel)

```bash
# Terminal 1:
cd /tmp/velum-app/dist && python3 -m http.server 3000 --bind 0.0.0.0

# Terminal 2:
npx --prefix /tmp/lt-install localtunnel --port 3000 --subdomain dyrne-app
# → https://dyrne-app.loca.lt
```

localtunnel install (if needed after reboot): `npm install -g localtunnel --prefix /tmp/lt-install`

## Build

```bash
cd /tmp/velum-app
npm install  # if node_modules missing
npx expo export --platform web --output-dir dist
# → dist/index.html + _expo/static/js/web/index-*.js (519KB)
```

## Files Changed Since Last Skill Update

New files from night builds (verify these exist):
- `src/utils/geocode.ts`
- `src/utils/sigil.ts`
- `src/utils/astrology.ts`
- All Tool*.tsx screens (previously stubs, now full implementations)

## Priority Adjustments

1. ~~Public access~~ → **DONE** (localtunnel works)
2. ~~Real AI backend~~ → code ready, needs OpenRouter API key from Brandon
3. Deploy to permanent URL (surge.sh signup, or Netlify/Vercel)
4. Visual polish pass
5. Phone QA testing (Brandon testing now)
