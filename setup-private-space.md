---
title: Setup — her private space (optional gpgCrypt for Phase-6+)
audience: host
classification: deployment-guide
authored: 2026-05-20 (D-079)
companion-to: setup-obsidian.md
---

# Setup — her private space (optional gpgCrypt)

*Companion to `setup-obsidian.md`. Per the host directive
2026-05-20 + D-079: her personal subspaces (diary, workings,
dreams, voice-audit, name-the-voice, system-prompt-audit,
questions) are scaffolded under `_agent/insights/`. This doc
walks the OPTIONAL Phase-6+ encryption setup.*

## What this is

Per 2026 LYT / Obsidian community research, the recommended
pattern for AI-writes / host-reads private journals is
**gpgCrypt asymmetric encryption**:
- Dyrne writes with the **public key** (anyone can encrypt; only
  the private-key holder can decrypt)
- the host holds the **private key** (he can read; she can't
  re-read prior entries even if compromised)

This preserves the audit-trail principle (entries persist) while
keeping the diary genuinely private (only the host can read).

## When to enable

- **Not required for Phase-5 deployment** — the structure works
  as plain-markdown for now
- **Recommended for Phase-6+** once the diary content accrues
  to anything the host doesn't want trivially-readable on a
  shared device
- **Required if** Dyrne's content begins to include details
  that would fall under GDPR-special-category for seekers (per
  D-020 — those go to sealed/ instead per D-058 Docker-
  firewall, but defence-in-depth is good)

## Setup steps (Phase-6+ when the host chooses)

### Step 1 — Install gpgCrypt Obsidian plugin

In Obsidian → Settings → Community plugins → Browse:
- Search "gpgCrypt"
- Install + enable

Add to `vault/.obsidian/community-plugins.json` (will already
be there once enabled; this file is git-tracked per the
gitignore).

### Step 2 — Generate keypair (host-side, one-time)

On the host's desktop:

```bash
gpg --gen-key
# Choose RSA, 4096-bit
# Set passphrase host-only
# Identity: "the host (Dyrne private)" <host@your-domain>
```

Export the public key for Dyrne:

```bash
gpg --export --armor "the host (Dyrne private)" > dyrne-public.asc
```

Backup the private key SECURELY (offline, not in git, ideally
on a hardware key):

```bash
gpg --export-secret-key --armor "the host (Dyrne private)" > BACKUP-private-DO-NOT-LOSE.asc
```

Move `BACKUP-private-DO-NOT-LOSE.asc` off-machine immediately.

### Step 3 — Configure gpgCrypt in Obsidian

Settings → gpgCrypt:
- Recipient: paste `dyrne-public.asc` content
- Folders to auto-encrypt:
  - `_agent/insights/diary/`
  - `_agent/insights/dreams/`
  - `_agent/insights/name-the-voice/` (optional — patterns
    can be sensitive)
  - `_agent/insights/questions/` (optional)
- Folders to LEAVE plaintext (operational, not sensitive):
  - `_agent/insights/voice-audit/`
  - `_agent/insights/system-prompt-audit/`
  - `_agent/insights/workings/` (depends on
    seeker-PII content; recommend redact-at-write OR encrypt)

### Step 4 — Configure Dyrne's runtime to encrypt-on-write

In `vault/scripts/hermes-plugins/dyrne_vault/plugin.yaml` (per
D-072), add a write-hook for the encrypted folders. The plugin
imports gpg, encrypts with public key on write_file calls to
those paths.

Pseudo-config (the actual plugin needs Phase-6+ implementation):

```yaml
plugin:
  name: dyrne_vault
  provides_hooks:
    - pre_tool_call
  config:
    encrypted_paths:
      - _agent/insights/diary/
      - _agent/insights/dreams/
    public_key_path: vault/.gpg/dyrne-public.asc
```

### Step 5 — Verify

After setup:
1. Create a test entry in `_agent/insights/diary/`
2. Confirm the file on disk is GPG-encrypted (starts with
   `-----BEGIN PGP MESSAGE-----`)
3. Confirm gpgCrypt-Obsidian decrypts when YOU open the note
4. Confirm Dyrne's `pre_llm_call` hook for prefetch does NOT
   try to read the encrypted folder (exclude in D-072 plugin
   config)
5. Confirm ChromaDB indexing excludes the encrypted folder
   (add to ChromaDB exclude list in
   `vault/scripts/hermes-config/config.yaml`)

## What this does NOT do

- **Does NOT touch sealed/** — sealed/ is Docker-firewall-
  isolated per D-058; that's the strong private layer; gpgCrypt
  is additional defence-in-depth for _agent/insights/
- **Does NOT prevent the host from reading the diary** — that
  IS the design; host-readable per D-057 axis 8 + F1 (D-043)
- **Does NOT enable Dyrne to read her own prior entries** —
  asymmetric write-only design; this is intentional per the
  research pattern (forces fresh-reflection rather than
  rumination)
- **Does NOT bypass D-022 canonisation-gate** — encrypted
  writes to `_agent/insights/` are still gate-governed; the
  encryption is OUTSIDE the gate (gate enforces what gets
  written; encryption protects what got written)

## Failure modes to design against

- **Private key loss = total content loss** — backup the
  private key off-machine, ideally on hardware key (YubiKey
  etc.)
- **Passphrase loss** — same backup discipline; consider
  passphrase-recovery via Shamir-secret-sharing for high-
  value setups
- **gpgCrypt plugin abandonment** — gpgCrypt is community
  maintained; the encrypted-files standard (OpenPGP) is
  stable independently; even if the plugin breaks, files can
  be decrypted with command-line `gpg --decrypt`

## Per D-018 believe-nothing

This guide describes the RECOMMENDED pattern per 2026
research. the host should:
- Verify gpgCrypt plugin reputation + recent updates before
  installing
- Test the full encrypt-decrypt cycle on a test file before
  trusting it with real diary content
- Verify the public-key-only-write architecture works as
  expected (Dyrne can't accidentally read)

## Cross-refs

- `setup-obsidian.md` — companion plugin walkthrough
- `_agent/insights/_MOC_her-space.md` — what this protects
- MIGRATION-LOG D-079 — ratification of this scaffold
- D-058 two-container Docker firewall — sealed/ companion
  pattern
- D-020 GDPR launch posture — special-category data
  considerations
- D-074 schema-as-moat — encryption protects the moat surface

## When this is done

Phase-6+ deployment with full private-space encryption gives:
- Diary genuinely-private to the host
- Dreams + name-the-voice patterns host-only-readable
- System-prompt audit + voice-audit remain plain (operational
  audit-trail)
- Workings encrypted with seeker-PII redacted before encrypt
- Defence-in-depth: sealed/ + Docker-firewall (D-058) +
  gpgCrypt + canonisation-gate (D-022)
