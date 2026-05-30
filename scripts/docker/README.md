---
title: Docker — two-container firewall (D-058)
audience: host
classification: deployment-component
authored: 2026-05-23 (D-083 Phase-6 build-item)
---

# Docker — two-container firewall (D-058)

*Phase-6 build-item per DEPLOY-RUNBOOK Step 8. Implements the D-058
two-container Docker firewall: public runtime + private sealed/
cold-storage that cannot be reached from public.*

## The guarantee (D-058)

**The public container NEVER mounts `sealed/`.** The private
container holds `sealed/`, has NO network egress (`network_mode:
none`), and shares NO volume with public. Cross-container access
fails by design. This is master-security cicada-coded-opsec +
D-020 GDPR special-category isolation at the deployment layer.

## Files

| File | Purpose |
|---|---|
| `docker-compose.yml` | the two services + the firewall mount rules |
| `Dockerfile.public` | Hermes + ChromaDB + plugin runtime |
| `Dockerfile.private` | minimal Alpine; sealed/ cold-storage |
| `entrypoint.public.sh` | installs plugins + config + reindex, launches Hermes |
| `.env.example` | non-secret runtime config template |
| `secrets/*.txt` | (gitignored) Docker secret files |

## Topology (Hostinger KVM1, D-036)

```
  HOST (KVM1: 1 vCPU / 4 GB / no-swap)
  ├── Ollama  (host process; CPU inference; :11434)
  │
  ├── dyrne-public  container
  │     ├── Hermes Agent + dyrne plugins + embedded ChromaDB
  │     ├── mounts: domains/ doctrine/ _agent/ (+ ro: scripts/ launchers/)
  │     ├── NImounts sealed/   ← ★ firewall (D-058)
  │     ├── reaches Ollama via host.docker.internal:11434
  │     └── controlled egress: git push, paid-API (D-036), gateways
  │
  └── dyrne-private  container
        ├── network_mode: none   ← no egress
        ├── mounts: sealed/  (ONLY here)
        └── host-exec-only cold storage
```

## Why Ollama on the host (not a container)

On the 4 GB / no-swap KVM1 (D-036), the model files + inference are
heaviest. Running Ollama on the host avoids double memory accounting
+ lets both the reindex script and the runtime share one model load.
Containers reach it via `host.docker.internal:11434` (the compose
`extra_hosts` host-gateway mapping).

## Deploy

```bash
cd scripts/docker
cp .env.example .env                       # fill non-secret config
mkdir -p secrets
printf '%s' "$ANTHROPIC_KEY" > secrets/anthropic_api_key.txt
printf '%s' "$GIT_TOKEN"     > secrets/git_token.txt
docker compose up -d --build
docker ps                                  # dyrne-public + dyrne-private
```

## Verify the firewall (★ the D-058 proof)

```bash
# Public CANNOT see sealed/ :
docker exec dyrne-public ls /vault/sealed 2>&1   # expect: No such file/dir

# Private HAS sealed/ but NO network :
docker exec dyrne-private ls /sealed             # expect: sealed contents
docker exec dyrne-private ping -c1 8.8.8.8 2>&1  # expect: network unreachable
```

## ⚠ Verification-gates (D-018, Phase-6)

These are designed-not-runtime-confirmed; confirm at deployment:
1. **Hermes runs cleanly in-container** — the `pip install hermes-
   agent` + `hermes serve` lines are assumed; confirm against the
   repo README. If Hermes ships an official Docker image, prefer it.
2. **Plugin discovery path** — `entrypoint.public.sh` copies plugins
   to `~/.hermes/plugins/memory/dyrne-vault/` + `~/.hermes/plugins/
   dyrne-vault/`; confirm via `hermes plugins` (DEPLOY-RUNBOOK 6b).
3. **The mount-exclusion holds** — run the firewall-verify commands
   above; if `sealed/` IS visible from public, the compose volume
   list leaked it — fix before any real PII (D-020).
4. **Memory budget** — `mem_limit: 3g` leaves ~1 GB for host +
   Ollama; watch `docker stats` + `free -h` during first inference;
   tune down if OOM.

## First-deploy advice (D-058 + D-020)

For the FIRST smoke-test you MAY run Hermes on the host directly
(DEPLOY-RUNBOOK Steps 4-7) and add this firewall BEFORE any sealed/
content or real-seeker data exists. Don't put PII in sealed/ until
the firewall-verify above passes.

## Cross-refs

- `../../DEPLOY-RUNBOOK.md` Step 8 — where this slots into the deploy
- `domains/technical/two-container-docker-firewall` — the D-058 atom
- `domains/security/cicada-coded-opsec-stack` — the opsec rationale
- MIGRATION-LOG D-058 + D-020 + D-083
