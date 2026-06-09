# Testing Expo Apps on Mobile Devices

## Option 1: Web Build (Quickest, No App Needed)

For immediate mobile testing without QR codes or client apps:

```bash
npx expo start --web --port 8082 --no-dev --minify --host lan
```

Access via phone browser: `http://YOUR_PUBLIC_IP:8082`

Works on any modern mobile browser. AsyncStorage falls back to localStorage on web.

## Option 2: Expo Go via Tunnel (Full Native Experience)

When you need native modules, push notifications, or production-fidelity testing:

### Prerequisites
```bash
npm install @expo/ngrok@^4.1.0   # Required for --tunnel flag
```

### Start with Tunnel
```bash
# Kill existing processes first
pkill -f expo 2>/dev/null; sleep 2

# Start with tunnel (default port 8081)
npx expo start --tunnel --no-dev
```

### Get the Tunnel URL
The tunnel URL is NOT reliably printed to stdout. Query ngrok's API:
```bash
curl -s http://localhost:4040/api/tunnels | python3 -c "
import json,sys
data=json.load(sys.stdin)
for t in data.get('tunnels',[]):
    print(t['public_url'],'->',t['config']['addr'])
"
```

### Connect from Expo Go
1. Install Expo Go from app store
2. Open Expo Go -> menu (three dots) -> "Enter URL manually"
3. Type: `exp://<subdomain>.exp.direct:443`
   - Example: `exp://4pham7c-anonymous-8081.exp.direct:443`

### Alternative: Browser Access via Tunnel
Open `https://<subdomain>.exp.direct` in any browser (no app needed).

## Option 3: Same-LAN Testing (No Tunnel)

If phone and server are on the same network:
```bash
npx expo start --lan --no-dev
```
Then in Expo Go, the app should appear automatically.

## Headless/Server Environments

On VPS or Docker containers without GUI:
- **Always use `--no-dev`** -- skips React Native DevTools which require libgtk-3.so.0
- The devtools error (libgtk-3.so.0: cannot open shared object file) is harmless noise
- Use `--host lan` to bind to all interfaces (not just localhost)
- Use `--minify` for production-like bundle size

## Troubleshooting

**"CommandError: Input is required" when starting tunnel:**
-> @expo/ngrok is not installed. Run `npm install @expo/ngrok@^4.1.0`

**Tunnel connects but Expo Go can't find the app:**
-> Use manual URL entry in Expo Go, not QR code scanning
-> The URL format is exp://<subdomain>.exp.direct:443 (note: port 443, not 8081)

**Port already in use:**
```bash
pkill -f expo; pkill -f metro; sleep 2
```

**Blank screen on web:**
-> Clear browser cache or use incognito mode
-> Check that `--host lan` is set (not just localhost)
-> Verify the server responds: curl -s -o /dev/null -w "%{http_code}" http://localhost:8082
