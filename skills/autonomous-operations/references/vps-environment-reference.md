# VPS Environment — Package Manager Reference

**Last verified:** 2026-05-31

## Do NOT use pip3 or pip

`pip3` and `pip` are **not available** on this VPS. Every attempt will fail with "command not found". `setuptools` is also not installed. Do not attempt `python3 -m pip` or `python3 -m ensurepip`.

## Use uv (the system package manager)

`uv` is at `/usr/local/bin/uv`, version 0.11.6.

### Quick Reference

```bash
# Initialize a new project (creates .venv, pyproject.toml, uv.lock)
cd /path/to/project
uv init

# Install packages into the project
uv add fastapi uvicorn python-multipart jinja2 aiofiles

# Run a script with the project's dependencies
uv run python3 main.py

# Run a module
uv run uvicorn main:app --host 0.0.0.0 --port 8080

# Check what's installed
uv pip list
```

### Pattern for New Backends

```bash
mkdir -p /opt/data/<project-name>
cd /opt/data/<project-name>
uv init
uv add fastapi uvicorn python-multipart jinja2 aiofiles
# Write main.py
uv run uvicorn main:app --host 0.0.0.0 --port <port> > /tmp/<project-name>.log 2>&1 &
```

**Note:** Projects go under `/opt/data/`, NOT `/opt/`. The `/opt/hermes/` directory is the Hermes Agent installation -- do not place project code there.

### Verified Working (2026-05-31)

FastAPI + uvicorn backend installed from scratch:
- `mkdir /opt/data/dyrnecipher-backend && cd /opt/data/dyrnecipher-backend`
- `uv init && uv add fastapi uvicorn python-multipart jinja2 aiofiles`
- `uv run uvicorn main:app --host 0.0.0.0 --port 8080`
- Server started and health check passed within 5 minutes

## Python Version

Python 3.13.5 at `/usr/bin/python3`

## Other Available Tools

- `git` -- available
- `gh` (GitHub CLI) -- available, authenticated
- `curl` -- available
- `node` / `npm` -- check if needed
- `docker` -- check if needed (likely not on KVM1)
- `lsof` -- NOT available
- `netstat` -- NOT available
- `ss` -- NOT available
- `fuser` -- exit code 127 (broken on this VPS -- do not use)

## Terminal Tool Pipe Limitation

The Hermes `terminal` tool blocks commands with pipes (`|`). Use `execute_code` + Python subprocess instead:

```python
import subprocess
subprocess.run(["pkill", "-f", "uvicorn.*8080"], capture_output=True)
```

## Reliable Server Kill Pattern

```python
import subprocess, time, socket
subprocess.run(["pkill", "-f", "uvicorn.*8080"], capture_output=True)
time.sleep(2)
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
assert sock.connect_ex(('0.0.0.0', 8080)) != 0, "Port still in use"
sock.close()
```

## write_file Silent Truncation (Large Files)

The `write_file` tool can silently truncate large content. For HTML/CSS/JS files larger than ~500 lines, the cutoff happens mid-file with no error.

**Fix:** Write each HTML page as a separate file. Do NOT inline all HTML into a single Python string constant in main.py. For the DyrneCipher app, each page is a separate file under `templates/`.

## TestClient Does NOT Work Against Background Servers

`fastapi.testclient.TestClient` creates a mock HTTP cycle in-process. It cannot reach a server running in a separate `terminal(background=true)` process.

**For integration tests against a running server:** Use `urllib.request`:

```python
import urllib.request, json

def call(method, path, data=None, token=None):
    h = {"Content-Type": "application/json"}
    if token: h["Authorization"] = f"Bearer {token}"
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(f"http://localhost:8080{path}", data=body, headers=h, method=method)
    return json.loads(urllib.request.urlopen(req).read())
```

**TestClient IS appropriate for:** unit tests, development iteration without starting a server.

## SQLite Binding Count Debug Pattern

**Error:** `sqlite3.ProgrammingError: Incorrect number of bindings supplied.`

**Cause:** Number of `?` placeholders != number of values in the tuple. Most common when a column is added to INSERT but tuple not updated.

**Fix:** Extract each value to a named variable before the INSERT:

```python
question = answers.get("category", "general")
db.execute(
    "INSERT INTO readings (user_id, reading_type, question, answers_json, result_json, tier_at_time) VALUES (?,?,?,?,?,?)",
    (user["id"], "quiz", question, json.dumps(answers), json.dumps(result), tier)
)
```
