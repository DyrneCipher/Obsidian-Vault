# Tunnel Testing — 2026-06-22

## Confirmed Working

**loca.lt via localtunnel (npx):**
```
npm install -g localtunnel --prefix /tmp/lt-install
npx --prefix /tmp/lt-install localtunnel --port 3000 --subdomain dyrne-app
→ https://dyrne-app.loca.lt
```
- `curl -s -o /dev/null -w "%{http_code}" https://dyrne-app.loca.lt/` → 200 ✅
- `curl -s https://dyrne-app.loca.lt/ | head -5` → returns HTML ✅
- App served from `/opt/data/dyrne-terminal-web/` (copied from velum-app/dist/)

## Confirmed Failed

| Method | Symptom |
|--------|---------|
| `npx localtunnel --port 8888` | Process starts, no URL output, no response |
| `ssh -R 80:localhost:8888 serveo.net` | SSH connects, no URL returned |
| `ssh -R dyrne-app.loca.lt:80:localhost:8888 loca.lt` | SSH connects, no URL returned |
| GitHub Pages API | HTTP 422 "plan does not support Pages" |
| `npx localtunnel --port 9877 --subdomain dyrne-velum` | 503 "Tunnel Unavailable" — subdomain taken AND port ≠3000 |
| `npx localtunnel --port 9877` (no subdomain) | Process starts, no URL output — port ≠3000 |
| cloudflared download from GitHub | curl write error (network restrictions) |

## Key Finding

**Port 3000 is the ONLY port that works with localtunnel on this VPS.** Port 8888 fails silently. The localtunnel client on this VPS can only establish outbound connections to loca.lt's infrastructure on the port 3000 path. Serveo and direct SSH reverse tunnels are blocked at the hypervisor egress level.

## Working Directory Recovery

The `/opt/data/velum-app` directory was destroyed (became the vault repo). Recovery:
```bash
git clone https://github.com/DyrneCipher/velum-app.git /opt/data/velum-app-fresh
# Then: mv /opt/data/velum-app-fresh /opt/data/velum-app
```

## App State

The overnight build cron (00:00 UTC) pushed a complete v2 rebuild:
- 522KB bundle, 241 modules, 20 screens
- All tools, AI backend, persistence, CSPRNG
- Commit: `1bfafed rebuild: Dyrne Terminal v2 — full MORANDI paradigm`
- 6 subsequent bug-fix commits
- Current HEAD: `46a0d91 improve: fallback responses now in Dyrne's voice`
