# Expo Build & Deploy Reference

## Project Location
`/opt/data/velum-app/` — Expo SDK 53, React Native 0.77

## Build Commands

### Web Export (static)
```bash
cd /opt/data/velum-app && npx expo export --platform web --output-dir dist
```
- Output: `dist/_expo/static/js/web/AppEntry-<hash>.js` (~500KB)
- Plus: `dist/index.html`, `dist/favicon.ico`, `dist/metadata.json`
- Bundle hash changes when source changes

### Dev Server (hot reload, not used for deployment)
```bash
cd /opt/data/velum-app && npx expo start --web --port 9877
```

## Serve Options

### Recommended: npx http-server
```bash
cd /opt/data/velum-app/dist && npx http-server -p 9877 --cors -s -g
```
- `--cors`: needed for cross-origin requests
- `-s`: suppress log output
- `-g`: enable gzip (reduces JS from 500KB → 140KB transfer)

### Broken: python3 -m http-server
**Never use this on this VPS.** Process hangs, port never binds, requests time out.

## Tunneling

### localtunnel (unreliable)
```bash
npx localtunnel --port 9877
```
URL in output: `https://<random-subdomain>.loca.lt`

**Known issues:**
- Frequently times out (408) on all requests
- JS bundle >500KB often times out even when HTML loads
- Service appears to rate-limit or block this VPS IP
- Recovery: wait and retry, or use fallback

### Fallbacks (need setup)
1. **ngrok**: `ngrok http 9877` — needs auth token
2. **cloudflared**: `cloudflared tunnel --url http://localhost:9877` — free, needs install
3. **Direct port**: `ufw allow 9877` + use VPS IP directly — needs root

## Verification
```bash
# HTML loads
curl -s --max-time 30 https://<tunnel-url>/

# JS bundle loads
curl -s --max-time 60 https://<tunnel-url>/_expo/static/js/web/AppEntry-*.js

# Local test (always works)
curl -s http://127.0.0.1:9877/
curl -s http://127.0.0.1:9877/_expo/static/js/web/AppEntry-*.js
```

## Key Files in dist/
```
dist/
  index.html                              (1.2KB shell, references JS bundle by hash)
  favicon.ico                             (14.5KB)
  metadata.json                           (49B)
  _expo/static/js/web/
    AppEntry-<hash>.js                    (490-510KB, the actual app)
    Crypto-<hash>.js                      (5.7KB, Web Crypto API fallback)
```

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `python3 -m http.server` hangs | VPS kernel/network config | Use `npx http-server` |
| Port 3000 blocked | Unknown (iptables? docker?) | Use port 9877 |
| JS bundle 408 from tunnel | localtunnel file size limit | Try ngrok/cloudflared; or use `-g` gzip flag |
| `ConfigError: Cannot resolve entry file` | Missing `expo/AppEntry.ts` | Create it (see SKILL.md) |
| `ERESOLVE` during npm install | React version mismatch | Match react-dom to project's React version |

## Bundle Sizes (MORANDI project)
- Chat wrapper only: ~508KB JS + 1.2KB HTML + 14.5KB favicon
- Gzipped: ~140KB JS transfer
- Modules: ~245 (Expo SDK 53 + React Native 0.77 + app code)
