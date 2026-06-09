# Tunnel Testing — Velum on Device

## ✅ WORKING: loca.lt via localtunnel (confirmed 2026-06-02, confirmed again 2026-06-22)

**This is the primary method for phone testing.**

```bash
# Step 1: Build the app
cd /opt/data/velum-app && npx expo export --platform web

# Step 2: Copy dist to a clean dir (NEVER cp dist/* into the project root)
cp -r dist /opt/data/dyrne-terminal-web

# Step 3: Start HTTP server on port 3000 (background)
cd /opt/data/dyrne-terminal-web && python3 -m http.server 3000 --bind 0.0.0.0

# Step 4: Start tunnel (background) — installs localtunnel if needed
npm install -g localtunnel --prefix /tmp/lt-install 2>/dev/null
npx --prefix /tmp/lt-install localtunnel --port 3000 --subdomain dyrne-app
# → https://dyrne-app.loca.lt
```

**Verified working (2026-06-22):**
- `curl -s -o /dev/null -w "%{http_code}" https://dyrne-app.loca.lt/` → 200 ✅
- JS bundle (522KB) loads and executes ✅
- Server response confirmed with `curl -s https://dyrne-app.loca.lt/ | head -5` ✅

**localtunnel install** (fast, ~1s): `npm install -g localtunnel --prefix /tmp/lt-install`

## ❌ FAILED Methods (confirmed 2026-06-22)

| Method | Why It Fails |
|--------|-------------|
| `ssh -R 80:localhost:3000 serveo.net` | SSH connects but no URL returned — egress filtering |
| `npx localtunnel --port 8888` (high port) | Silent failure — use port 3000 only |
| `ssh -R dyrne-app.loca.lt:80:localhost:8888 loca.lt` | Port 8888 not reachable — use port 3000 |
| GitHub Pages | Paid plan required (HTTP 422 on free tier) |
| Direct IP (172.16.1.2) | Inbound HTTP broken at hypervisor level |
| Surge.sh | Needs interactive email signup (no email access) |

**Key insight:** Only `npx localtunnel --port 3000 --subdomain dyrne-app` (which connects to loca.lt) works. The localtunnel client talks to loca.lt's servers on an allowed port/protocol. Serveo and direct SSH tunnels are blocked.

## Port Reference

| Port | Status | Use |
|------|--------|-----|
| 8080 | **OCCUPIED** | uvicorn `dyrneipher-backend` (FastAPI). Serves `arcane-key-v2` HTML pages, NOT the Expo app. **Do NOT use.** |
| 3000 | **FREE** | Serve the Expo dist directory. Use this for localtunnel. **ONLY port that works with tunnel.** |
| 8888 | free | Local testing only — tunnel doesn't reach this port from outside |

## ⚠️ Python `http.server` WORKS on this VPS

```bash
cd /opt/data/dyrne-terminal-web && python3 -m http.server 3000 --bind 0.0.0.0
```