# Tunnel & Remote Access — What Works (June 2026)

## The Problem

The VPS (187.77.178.110) has broken inbound HTTP. TCP handshake completes, HTTP headers arrive, but **content body is always empty** for remote connections. This affects:
- Direct IP access
- localtunnel (connection times out)
- serveo (redirects to landing page)
- cloudflared (dies silently)
- ngrok CLI (API version mismatch)

Outbound works fine. The issue is exclusively inbound HTTP from external IPs.

## What DOES Work: surge.sh

Surge static hosting is the **only method that successfully serves the app to remote devices**.

```bash
# One-time install
npm install surge --prefix /tmp/surge-install

# Build + deploy
cd /opt/data/velum-app
npx expo export --platform web --output-dir dist
cd dist && /tmp/surge-install/node_modules/.bin/surge --domain dyrne-terminal.surge.sh

# App is live at: https://dyrne-terminal.surge.sh
```

## Why Surge Works

Surge hosts files on their own CDN. The VPS only pushes files outbound (which works). Surge serves them to the world.

## Testing Workflow

1. Build: `npx expo export --platform web --output-dir dist`
2. Deploy: `cd dist && surge --domain dyrne-terminal.surge.sh`
3. Test on phone: open `https://dyrne-terminal.surge.sh`
4. Iterate: make changes, rebuild, redeploy

## Notes
- Bundle: ~700KB JS, loads fast on mobile
- Surge free tier: re-auth every few days (`surge login`)
- Expo dev server NOT needed (static export only)
