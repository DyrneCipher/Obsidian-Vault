# Remote Ollama — Using Another Machine as Your Inference Backend

## When to Use This

When your local machine (e.g. a VPS with 3.8 GB RAM) can't run the models you need locally:
- Model is 9+ GB (e.g. Regent-Dominique) and you only have 1.5 GB available
- You have access to another machine with 16+ GB RAM
- You want to keep your Hermes setup on the VPS but offload inference

## Architecture

```
+------------------+         +----------------------+
|   VPS (Hermes)   |  HTTP   |  Other Machine       |
|                  | ------> |  (16+ GB RAM)        |
|  config.yaml:    |         |  Ollama serving on   |
|  base_url:       |         |  0.0.0.0:11434       |
|  http://<ip>:... |         |  regent-dominique    |
+------------------+         +----------------------+
```

## Setup on the Big Machine (the Ollama host)

1. Install Ollama:
```
curl -fsSL https://ollama.com/install.sh | sh
```

2. Pull the model you need:
```
ollama pull <model-id e.g. regent-dominique>
```

3. Serve on all interfaces (bind to 0.0.0.0 so the VPS can reach it):
```
OLLAMA_HOST=0.0.0.0 OLLAMA_PORT=11434 ollama serve
```

4. Verify it's accessible:
```
ollama ps  # confirm model is loaded
```

5. Find the IP the VPS needs:
```
hostname -I
# or
ip addr show | grep 'inet '
```

## Test Connectivity from the VPS

```
curl http://<ollama-host-ip>:11434/api/tags
# Should return JSON with model names
```

If this fails, check:
- Firewall on the big machine allows port 11434
- If on different networks: use Tailscale, ngrok, or SSH tunnel

## Point Hermes at the Remote Ollama

Edit config.yaml on the VPS:
```yaml
model:
  default: "regent-dominique"
  provider: "ollama"
  base_url: "http://<ollama-host-ip>:11434"
```

Or use the model swap script:
```
python3 /opt/data/scripts/swap_model.py default regent-dominique
```

Then `/reset` the Hermes session so it picks up the new config.

## Security Note / Recommended Default

**SSH tunnel is the recommended default.** It requires zero exposure on the Ollama host, works encrypted end-to-end, and needs no firewall rules.

```powershell
# On Windows big machine — serve on localhost only (default, safe):
ollama serve

# On the VPS, create the tunnel (run in a dedicated terminal, keep it open):
ssh -f -N -L 11434:localhost:11434 user@<big-machine-ip>

# Then on the VPS, point Hermes at localhost — traffic goes through the encrypted tunnel:
# base_url: http://localhost:11434
```

`OLLAMA_HOST=0.0.0.0` exposes the Ollama API to the network with **no auth** by default. Only use this if both machines are on a private network (Tailscale, LAN, VPN) AND port 11434 is firewalled to the VPS IP. SSH tunnel avoids all of this.

## Cleanup

When done, on the big machine:
```
ollama stop <model>
# Optional: ollama rm <model> to free disk
```

On the VPS, swap back:
```
python3 /opt/data/scripts/swap_model.py default <normal-model>
```

## Key Lesson (2026-05-26)

**When you hit a hardware constraint, don't describe the problem -- route around it.**
If the local machine can't run a model, the first suggestion should be: use another machine.
Any machine with 16+ GB RAM can serve Ollama. The inference backend and the Hermes agent don't need to be on the same box.
