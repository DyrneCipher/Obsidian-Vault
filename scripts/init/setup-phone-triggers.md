---
title: Setup phone triggers — claude:// URI handler for the host's phone
audience: host
classification: build-runbook
---

# Setup phone triggers (the host's phone)

*Optional setup for the v1 launcher buttons (Phase 5F add-on
ratified D-059). Lets you tap markdown deep-links in `launchers/`
and have them fire Hermes commands on the VPS.*

Three trigger paths, from easiest to most-powerful:

## Path 1 — SSH only (no setup, works immediately)

If you have Termius / iSH / Blink Shell on your phone with an SSH
key registered for the VPS, each launcher file shows the equivalent
`ssh dyrne@<VPS-IP> '<command>'` you can copy-paste. **No setup
beyond the SSH key.** This is the path that always works.

## Path 2 — `obsidian://` URI handler (if you use Obsidian-mobile)

1. Install Obsidian-mobile on your phone.
2. Install the Obsidian community plugin **Shell Commands** (or
   **Advanced URI**).
3. Open the cloned vault in Obsidian-mobile.
4. Configure Shell Commands with one alias per launcher (the
   launcher files have the URI scheme embedded).
5. Tap the link in any launcher file to fire the command.

Note: Shell Commands runs LOCALLY on your phone — the actual fire-
to-VPS still goes through SSH (Termius integration is one option).

## Path 3 — `claude://` URI handler (Anthropic mobile, if available)

If you have a `claude://` URI handler installed on your phone
(Anthropic Mobile or a custom shortcut), the launcher files use the
scheme directly. The handler bridges to the VPS via a configured
endpoint. **Most setup, lowest friction once configured.**

Configuration:

```bash
# On the VPS, in the public container's local-only HTTP endpoint:
# (already configured via docker-compose.yml; port 127.0.0.1:8081)
# expose ngrok / Tailscale to your phone, or use the VPS public IP
# behind a token check (recommended).
```

## Setting up the SSH key (Path 1 prerequisite)

```bash
# On your phone (Termius / iSH):
ssh-keygen -t ed25519 -C "host-phone@dyrne-vault"
# Copy the public key

# On the VPS:
# As the dyrne user
mkdir -p ~/.ssh
chmod 700 ~/.ssh
echo "<paste the public key>" >> ~/.ssh/authorized_keys
chmod 600 ~/.ssh/authorized_keys
```

Test:

```bash
ssh dyrne@<VPS-IP> 'echo hello'
```

If that prints `hello`, the launchers' SSH-fallback path works for you.

## Security notes (D-057 axis 4 adversarial-default applies)

- **Use SSH key auth only.** Disable password auth on the VPS.
- **Use a non-root user** (the `dyrne` user; `sudo` only when
  needed).
- **Restrict the launcher scripts** to only the commands you've
  whitelisted — they should NEVER accept arbitrary shell strings
  from phone-side input. Each launcher script validates its
  arguments.
- **Two-container Docker enforces** that even a compromised
  launcher couldn't touch sealed/.

Per GC-002: no launcher triggers destructive operations without
explicit confirmation paths.
