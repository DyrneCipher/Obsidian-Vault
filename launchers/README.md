---
title: launchers/ — the host's phone-readable command triggers
audience: host-on-phone
classification: v1 add-on ratified D-059
governing: D-057 axis 8 (host-readable from phone)
---

# launchers/

*Markdown files containing clickable deep-links the host can tap on
his phone to trigger common Hermes commands. Per D-057 axis 8 +
D-059 v1 add-ons ratified.*

Tap the link in your markdown reader (Obsidian-mobile, GitHub mobile,
or any reader supporting custom URI schemes) to fire the command.

The link schemes:
- `claude://` — passes through to a local handler script on the VPS
  that calls a Hermes-skill (the Hermes-side handler runs the
  command).
- `obsidian://` — Obsidian-vault-local commands (useful if you use
  Obsidian-mobile to read the vault).
- `ssh://` — SSH directly into the VPS to trigger a command (require
  pre-shared key + the iSH / Termius app).

If a launcher doesn't work on your phone, the file body shows the
equivalent SSH one-liner you can run via Termius.

## Available launchers

### Operational
- [[check-burn-vs-revenue]] — current burn rate, revenue, ROIC,
  runway estimate.
- [[weekly-retrospective]] — trigger her to write the B-loop weekly
  retrospective if not yet written.
- [[daily-pulse]] — trigger today's A-loop daily pulse.
- [[session-state]] — show the most recent session-state file
  (what she was working on last).

### Adversarial-default observation (D-057 axis 4)
- [[audit-competitor]] — kick off a competitor-audit run on a named
  competitor.
- [[study-platform]] — kick off a platform-study session for a
  named platform.
- [[scan-events]] — scan event-driven heartbeat C-loop observations.

### Earned-insights moat (D-057 axis 5)
- [[show-insight-of-the-day]] — surface the most-recently-promoted
  insight from the dreaming-cron.
- [[reindex-vault]] — rebuild the vector index from markdown.

### Watch-and-practise (D-057 axis 2)
- [[ingest-pdf]] — ingest a PDF from a path or URL.
- [[ingest-transcript]] — ingest a YouTube transcript or article.

### Admin
- [[git-status]] — vault git-status; show uncommitted files.
- [[git-pull-and-show]] — pull latest, show changes since your last pull.

---

*Each launcher file gives the tap-link + the SSH fallback + the
expected output. Per GC-002: no launchers trigger destructive
operations.*
