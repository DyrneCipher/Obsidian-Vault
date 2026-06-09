---
name: hermes-docker-environment
description: "Docker container environment constraints and workarounds for Hermes agent DevOps operations — Python package installation, virtual environments, filesystem permissions, tool availability. Load when working inside the Hermes Docker container."
---

# Hermes Docker Environment — Constraints & Workarounds

## Agent Context

The Hermes agent runs **inside a Docker container** as user `hermes` (uid 10000). This environment has a specific set of constraints that deviate from a standard Linux development environment. This skill documents the known constraints and proven workarounds.

## User & Privilege Model

- **Agent user:** `hermes` (uid 10000, gid 10000)
- **No `sudo` available:** The `sudo` binary does not exist in this container. Commands requiring elevated privileges **cannot** be executed by the agent.
- **Root access:** Only Brandon (the operator) can execute root-level commands from outside the container.

## Filesystem Permissions

### The Core Problem

Files and directories created by earlier processes (or by Brandon running as `root`) may be owned by `root`. The `hermes` user **cannot write to root-owned directories** and **cannot change ownership** (no `sudo`/`chown`).

This manifests as:
```
ERROR: Could not install packages due to an OSError: [Errno 13] Permission denied: '...'
```

### The Fix Pattern

When `pip install` fails with `[Errno 13] Permission denied`:

**Step 1: Check directory ownership**
```bash
ls -ld /path/to/venv/lib/python3.13/site-packages/
ls -ld /path/to/venv/share 2>/dev/null
```

**Step 2: If ANY venv subdirectory is owned by root, ask Brandon to run chown on the ENTIRE venv:**
```bash
chown -R hermes:hermes /path/to/venv
```
> **Critical:** Chowning only `site-packages/` is NOT enough. pip may need to create `share/`, `include/`, or other subdirs owned by root. Always chown the entire venv recursively.

**Step 3: Alternative — create a fresh venv as hermes from scratch**
```bash
cd /opt/hermes
python3 -m venv velum_venv
. velum_venv/bin/activate
pip install <packages>
```
This works because the venv is created and owned by `hermes` from the start. Use this approach when the existing venv has广泛的 root ownership.

### Installing Web Dependencies for Expo

Expo web builds require additional packages that are NOT included by default:
```bash
npm install react-dom@<matching-react-version> react-native-web@0.19.13 @expo/metro-runtime@~4.0.1 --legacy-peer-deps
```
> **Version lock:** The project uses React 18.3.1 (Expo 53). Do NOT install `react-dom@19` — it requires React 19 and will fail with ERESOLVE. Match the react-dom version to the project's React version.

### Expo Entry File

If `package.json` has `"main": "expo/AppEntry.ts"` but the file doesn't exist, the web server will fail with:
```
ConfigError: Cannot resolve entry file
```
Create it:
```bash
mkdir -p expo
echo 'import { registerRootComponent } from "expo"; import App from "../App"; registerRootComponent(App);' > expo/AppEntry.ts
### Writable Paths

Known writable by `hermes`:
- `/opt/hermes/` — agent home directory

Known problematic:
- `/opt/data/velum-app/.venv/` — if created by root process
- `/tmp/` — sometimes restricted; test first

## Expo Web Development

### Web Dependencies

Expo web builds require packages not included by default. Install with version-matched React:
```bash
npm install react-dom@18.3.1 react-native-web@0.19.13 @expo/metro-runtime@4.0.1 --legacy-peer-deps
```

### Entry File

Create `expo/AppEntry.ts` if missing:
```typescript
import { registerRootComponent } from "expo";
import App from "../App";
registerRootComponent(App);
```

### TypeScript JSX Pitfalls

Nested template literals inside JSX curly braces cause cryptic `'}' expected` errors. Use string concatenation instead:
```typescript
// BAD: nested backticks in JSX
{condition ? `text ${obj.field ? `nested ${x}` : ''}` : 'fallback'}

// GOOD: string concatenation
{condition ? 'text ' + obj.field + ' more' : 'fallback'}
```

### React Native Web — Streaming State Bug

When capturing streaming API responses in React state, the final message assembly sees a **stale closure** — `streamed` state is empty even though tokens were received. Fix with a ref:

```typescript
// BAD: stale closure on streamed state
const [streamed, setStreamed] = useState('');
await sendMessageStream(messages, (ch) => setStreamed(p => p + ch), () => {});
// streamed is STILL EMPTY here — React hasn't flushed the update
setMsgs(p => [...p, { content: streamed }]); // ← empty!

// GOOD: use ref for accumulation, state for rendering
const streamedRef = useRef('');
const [streamed, setStreamed] = useState('');
let fullResponse = '';
await sendMessageStream(
  messages,
  (ch) => { streamedRef.current += ch; setStreamed(streamedRef.current); },
  () => { fullResponse = streamedRef.current; }
);
const finalMsg = fullResponse || streamedRef.current || fallback;
setMsgs(p => [...p, { content: finalMsg }]);
```

## Python Environment

### Virtual Environment Creation

The container has Python 3.13. `venv` module is available:
```bash
python3 -m venv /opt/hermes/my_venv
```

### pip install Behavior

- `--break-system-packages` requires root — not available
- Always install inside an activated virtual environment owned by hermes
- Install heavy packages individually if RAM constrained (scipy ~35MB, matplotlib ~9MB, astropy ~10MB)

### Hermes Agent Upgrade Path (Updated 2026-06-04)

**`hermes update` requires approval** — it restarts the gateway and kills running agents. In cron/autonomous sessions, this means the command blocks waiting for user confirmation that never comes. Do NOT use `hermes update` in autonomous contexts.

**Correct upgrade path for root-owned venvs:**

1. Check current version: `/opt/hermes/.venv/bin/hermes --version`
2. Check latest: `/opt/hermes/.venv/bin/pip index versions hermes-agent`
3. If venv is root-owned (check: `stat -c "%U" /opt/hermes/.venv/bin/dotenv`):
   - **Ask Brandon to run:** `sudo chown -R hermes:hermes /opt/hermes/.venv/`
   - Then: `/opt/hermes/.venv/bin/pip install --upgrade hermes-agent`
4. If venv is hermes-owned: just run `pip install --upgrade hermes-agent` directly
5. Verify: `hermes --version`

**Version history (for reference):**
| Version | Date | Key Changes |
|---------|------|-------------|
| v0.13.0 | 2026.5.7 | Current install |
| v0.14.0 | 2026.5.16 | SuperGrok OAuth, `/handoff`, cold-start perf |
| v0.15.0 | 2026.5.28 | Massive refactor (-76% code), Kanban multi-agent, 4,500x faster session_search |
| v0.15.1 | 2026.5.29 | Dashboard reload fix, skills.sh catalog 858→19,932 |
| v0.15.2 | 2026.5.29 | Packaging fix (plugin.yaml manifests) |

**Note:** AGENTS.md may reference a target version (e.g., v0.15.2) while the actual install is older. Always verify with `hermes --version`.

## Tool Availability

### Available
- `terminal` — shell command execution (USE THIS for shell commands)
- `write_file` / `read_file` — file I/O
- `web_search` — via Tavily API
- `execute_code` — Python subprocess execution (sandboxed)
- `ps` / `grep` / `kill` / `pkill` — process management

### NOT Available
- `sudo` — does not exist in container
- `fuser` — does NOT exist on this VPS. Never use `fuser -k`. Use `kill -9 $(ps aux | grep ... | awk '{print $2}')` instead.
- `ss` — may not exist. Use `netstat -tlnp` as fallback.
- `lsof` — may not exist.
- `run` — this tool does NOT exist; always use `terminal` for shell commands

## Process Management (CRITICAL)

**`fuser` does NOT exist on this VPS.** Using it causes silent failures and infinite retry loops.

To kill processes by name:
```bash
pkill -9 -f "expo"
pkill -9 -f "metro"
```

To kill processes by port (when `ss` is unavailable):
```bash
kill -9 $(ps aux | grep -E "http.server|localtunnel" | grep -v grep | awk '{print $2}')
```

To check what's listening:
```bash
netstat -tlnp 2>/dev/null | grep :8082
```

## Expo Build & Deploy Pipeline (updated 2026-06-04)

### Build (Metro bundler — NOT webpack)
```bash
cd /opt/data/velum-app-fresh && npx expo export --platform web --output-dir dist
```
⚠️ `npx expo export -p web` fails with "can only be used with Webpack" on Metro projects.
⚠️ If the dist bundle is empty/missing JS, use `--clear` to force a full rebuild:
```bash
npx expo export -p web --clear
```

### Serve (Option A: python http.server — WORKS)
```bash
cd /opt/data/velum-app-fresh/dist && python3 -m http.server 9877 --bind 0.0.0.0
```
- Use `--bind 0.0.0.0` for external access.
- Port must be free — check with `curl -s http://localhost:<port>` first.

### Serve (Option B: npx http-server)
```bash
cd /opt/data/velum-app-fresh/dist && npx http-server -p 9877 --cors -s
```

### Start Expo Dev Server (for hot reload)
The reliable way is via `execute_code` Python subprocess:
```python
proc = subprocess.Popen(
    ['npx', 'expo', 'start', '--web', '--port', '9877', '--no-dev'],
    stdout=log_file, stderr=subprocess.STDOUT
)
# Then poll urllib.request.urlopen('http://localhost:9877') until 200
```
NOT via `terminal()` foreground mode — `&` doesn't background properly in foreground terminal commands.

### Tunnel (UNRELIABLE on Hostinger VPS)
```bash
# Install ngrok dependency first (required for --tunnel flag)
npm install @expo/ngrok@^4.1.0

# Option 1: Expo tunnel (requires @expo/ngrok)
npx expo start --tunnel --no-dev

# Option 2: localtunnel
npx localtunnel --port 9877

# Option 3: serveo (SSH tunnel)
ssh -R 80:localhost:9877 serveo.net -N -o StrictHostKeyChecking=no
```
⚠️ **Hostinger VPS firewall blocks all ports except 80 and 443.** Tunnels (serveo, localtunnel, expo --tunnel) frequently return 503 on this VPS. None are reliable.
⚠️ Port 80 externally is intercepted by Hostinger's redirect service (HTTP→HTTPS→404). Cannot be used for custom apps.
⚠️ If you need external access, the only reliable options are: (a) proper domain + SSL on port 443, or (b) ngrok with a paid account.

### Verify
```bash
curl -s -o /dev/null -w "%{http_code}" http://localhost:9877/
```

See `references/expo-build-deploy-2026-06-04.md` for Velum-specific build notes.

### VPS Network Diagnostics

When debugging external access:
```bash
# Check what's listening (hex port numbers)
cat /proc/net/tcp | python3 -c "
import sys
for line in sys.stdin.readlines()[1:]:
    parts = line.split()
    if len(parts) > 1 and parts[3] == '0A':
        port = int(parts[1].split(':')[1], 16)
        print(f'Port {port}')
"

# Test local vs external
curl -s -o /dev/null -w "%{http_code}" http://localhost:9877/
curl -s -o /dev/null -w "%{http_code}" http://187.77.178.110:9877/

# Check if port is bindable
python3 -c "
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    s.bind(('0.0.0.0', 80))
    print('Port 80: CAN bind')
    s.close()
except Exception as e:
    print(f'Port 80: CANNOT bind - {e}')
"
```
