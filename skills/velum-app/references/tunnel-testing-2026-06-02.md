# Tunnel Testing Results — 2026-06-02

## Tests Performed

### localtunnel
```
npx localtunnel --port 8888
```
**Result:** Process starts, runs indefinitely, produces NO output. No URL returned.
**Verdict:** BLOCKED — outbound connection to localtunnel servers fails silently.

### serveo.net (SSH tunnel)
```
ssh -o StrictHostKeyChecking=no -R 80:localhost:8888 serveo.net
```
**Result:** SSH connection establishes, process runs, produces NO output. No URL returned.
**Verdict:** BLOCKED — outbound SSH reverse tunnel fails silently.

### GitHub Pages
```
gh api repos/DyrneCipher/velum-app/pages --method POST --field source.branch=gh-pages
```
**Result:** HTTP 422 — "Your current plan does not support GitHub Pages for this repository."
**Verdict:** BLOCKED — free GitHub plan doesn't enable Pages.

### Surge.sh
```
/tmp/surge-install/node_modules/.bin/surge dist/ dyrne-terminal.surge.sh
```
**Result:** Interactive signup blocks on stdin. Requires email + password creation.
**Verdict:** NEEDS MANUAL SETUP — first deploy requires interactive email signup. After that, automatic.

### Direct IP
```
python3 -m http.server 8888
```
**Result:** Server starts, responds on localhost. No public IP available (VPS is 172.16.1.2 internal only).
**Verdict:** BLOCKED — no inbound HTTP to this VPS.

## Working Deployment Options (in order)

1. **Surge.sh** — needs one-time interactive signup, then `cd dist && surge --domain dyrne-terminal.surge.sh`
2. **Manual zip upload** — zip dist/, drag-drop to tiiny.host or static.run
3. **GitHub Pages** — if Brandon upgrades to GitHub Pro

## VPS Network Profile
- Inbound HTTP: BLOCKED at hypervisor
- Outbound tunnel services (localtunnel, serveo): BLOCKED
- Outbound HTTPS (GitHub API, npm): WORKS
- Outbound SSH: WORKS (but serveo tunnel fails)
- Internal IP: 172.16.1.2 (Hostinger KVM1)
