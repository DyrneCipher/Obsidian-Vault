# VPS Environment Facts — Dyrne Terminal (velum-app)

**Last updated**: 2026-06-23

## CRITICAL: Inbound HTTP Is Broken

**The VPS cannot serve HTTP to remote clients.** This is NOT a firewall issue:
- `iptables` has no blocking rules
- TCP handshake completes successfully
- HTTP headers arrive at the client
- **Body is always empty** (exit 0, zero bytes)

This is a provider-level restriction or broken hypervisor network stack.

**Implication**: You CANNOT test the app from a phone/browser by pointing at this VPS. Period.

**Workarounds**:
- Test locally: clone repo → `npm install` → `npx expo start`
- Deploy static build to GitHub Pages / Vercel / Netlify
- SSH into VPS: `curl http://127.0.0.1:9877/`

## Ports
- **Port 3000**: BLOCKED. Never use.
- **Port 9877**: WORKS for local serving only.
- **Port 8080**: Taken by uvicorn backend.

## Tunneling — ALL Methods Failed (2026-06-23)

Every tunnel method was exhaustively tested and ALL FAILED:
- **localtunnel**: Resolves DNS, connects, but proxies return service homepage
- **serveo**: Connects but redirects to serveo landing page
- **ngrok**: Binary dies silently (API version mismatch)
- **cloudflared**: Binary dies silently
- **Direct IP**: Headers arrive, body empty

**Do NOT try more tunnel methods. The VPS network is broken.**

## HTTP Server
- Python http.server: NEVER BINDS. Do not use.
- Node.js http-server: `npx http-server -p 9877 --cors -s --gzip`
- Expo dev server: `npx expo start --web --port 9877 --no-dev`

## Background Processes

**NEVER use `&` in terminal commands.** Always fails.
**ALWAYS use `terminal(background=true)`.**

## Build
- `cd /velum-app && npx expo export --platform web --output-dir dist`
- ~703KB JS bundle, ~7s incremental

## Process Cleanup
- `pkill -f "localtunnel|serveo|ngrok|cloudflared|http.server"`
- `fuser 9877/tcp` — check port (not `lsof`)
