# Expo Build & Deploy — Session Notes (2026-06-04)

## Project: velum-app-fresh
- Expo SDK 56, React Native 0.85.3, Metro bundler (NOT webpack)
- TypeScript, React 18.3.1

## Build Commands That Work

### Static export (preferred for deployment)
```bash
npx expo export --platform web --output-dir dist
```
- Produces `dist/` with `index.html`, JS bundle, favicon
- Bundle size: ~545KB for Velum v2
- If dist is empty/missing JS: `npx expo export -p web --clear`

### Dev server (for hot reload)
```bash
npx expo start --web --port 9877 --no-dev --minify --host lan
```
- Must be started via `execute_code` Python subprocess, NOT `terminal()` foreground
- Poll `urllib.request.urlopen('http://localhost:9877')` until 200

## Build Commands That FAIL

| Command | Error | Fix |
|---------|-------|-----|
| `npx expo export -p web` | "can only be used with Webpack" | Use `--platform web` instead of `-p web` |
| `npx expo build:web` | "not supported in local CLI" | Use `npx expo export` |
| `npx expo start --tunnel` | "package @expo/ngrok is required" | `npm install @expo/ngrok@^4.1.0` first |
| `npx expo start --tunnel` (after install) | 503 on Hostinger VPS | Tunnels unreliable; use static export + python server |

## Hostinger VPS Network Constraints

- **Firewall**: Only ports 80 and 443 open externally
- **Port 80**: Intercepted by Hostinger redirect (HTTP→HTTPS→404)
- **Port 443**: Returns 404 (no server configured)
- **All other ports**: Blocked
- **Tunnels**: serveo, localtunnel, expo --tunnel all unreliable (frequent 503s)
- **Solution**: Need proper domain + SSL on port 443, or ngrok paid account

## Serving the Static Bundle

```bash
# Simplest — python http.server
cd dist && python3 -m http.server 9877 --bind 0.0.0.0

# Alternative — npx http-server with CORS
cd dist && npx http-server -p 9877 --cors -s
```

## Key Files
- `App.tsx` — main app entry
- `src/navigation/AppNavigator.tsx` — screen routing
- `src/screens/` — 19 screen files
- `src/utils/` — utility modules (draw, numerology, gematria, seed-key, etc.)
- `src/data/cards.ts` — 78-card tarot database
