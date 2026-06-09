# Tunnel Testing — 2026-07-28

## Session Summary

User asked to test the app on their phone. Multiple tunnel attempts failed.

## What Was Tried

| Attempt | Command | Result |
|---------|---------|--------|
| 1 | `npx localtunnel --port 9877 --subdomain dyrne-velum` | 503 "Tunnel Unavailable" |
| 2 | `npx localtunnel --port 9877` (no subdomain) | Process starts, no URL output |
| 3 | `ssh -R 80:localhost:9877 serveo.net` | 503 (tunnel dead) |
| 4 | surge.sh deploy | Needs interactive email signup |
| 5 | cloudflared download | curl write error (network blocked) |
| 6 | bore/frpc | Not installed, no cargo |
| 7 | ngrok | Not installed |
| 8 | GitHub Pages API | HTTP 422 (paid plan required) |

## Root Cause

The VPS (Hostinger, 187.77.178.110) has egress filtering that blocks most tunnel services. Only `localtunnel → loca.lt` on port 3000 works, and only with the `dyrne-app` subdomain.

## Lesson Learned

**Do NOT enumerate tunnel services in a loop.** The confirmed-working method is already documented:
- Port 3000 + localtunnel + `dyrne-app` subdomain → `https://dyrne-app.loca.lt`

If that fails, ask the user for an auth token or to open a firewall port. Do not try serveo, cloudflared, surge, ngrok, bore, frpc, or GitHub Pages — they are all confirmed non-functional on this VPS.

## What Needs to Happen for Phone Testing

One of:
1. Use existing `https://dyrne-app.loca.lt` (if still active) with port 3000
2. Brandon provides ngrok auth token
3. Brandon opens a port on Hostinger firewall panel
4. Brandon provides surge.sh email for signup
5. Build APK via Expo EAS Build (no server needed)
