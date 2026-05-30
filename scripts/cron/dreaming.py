#!/usr/bin/env python3
"""
dreaming.py — nightly promotion of recurring patterns.

Inspired by open-claw's "dreaming" pattern (6-Levels framework Level 3):
read through daily-notes, score them, promote recurring patterns
into longer-lived insight files.

Per D-054b: this is one of several SEPARATE scheduled processes
(coexisting with daily-checkpoint, post-decision-review, believe-
nothing-pass — they do NOT collapse into one runtime).

Per GC-002: NEVER deletes source markdown. Promoted content is
COPIED with cross-references, not moved.

Per D-022: promotion is autonomous for minor patterns; flags
candidates for host-review at the major-pattern threshold.

Ratified per D-059. Cron schedule: nightly at 03:00 (configurable).

Usage:
    dreaming.py [--vault PATH] [--lookback-days 7]
                [--recurrence-threshold 3] [--major-threshold 7]
                [--dry-run]
"""

from __future__ import annotations

import argparse
import datetime as dt
import logging
import os
import re
from collections import Counter
from pathlib import Path


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--vault", default=os.environ.get(
        "DYRNE_VAULT_ROOT", "/opt/dyrne/vault"))
    p.add_argument("--lookback-days", type=int, default=7,
                   help="how far back to scan daily-notes")
    p.add_argument("--recurrence-threshold", type=int, default=3,
                   help="N occurrences across daily-notes → promote "
                        "to topic-insight (autonomous)")
    p.add_argument("--major-threshold", type=int, default=7,
                   help="N occurrences → flag for host-review (D-022 "
                        "major-canonisation gate)")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--verbose", "-v", action="count", default=0)
    return p.parse_args()


# Lightweight pattern extraction: H2/H3 headers + bold-tagged terms
# Sophistication can grow; this is the v1 scoring function. She may
# evolve it (per dyrne-vault-and-persistence.md: "dreaming-cron
# recurrence threshold + scoring function" is hers).
TAG_RX = re.compile(r"\*\*([^*]{3,40})\*\*")
HEADER_RX = re.compile(r"^#{2,3}\s+(.{3,80})$", re.MULTILINE)


def extract_tags(text: str) -> list[str]:
    tags = HEADER_RX.findall(text) + TAG_RX.findall(text)
    return [t.strip().lower() for t in tags if len(t.strip()) >= 3]


def main() -> int:
    args = parse_args()
    log_level = logging.WARNING - (10 * args.verbose)
    logging.basicConfig(level=log_level,
                        format="%(asctime)s %(levelname)s %(message)s")
    log = logging.getLogger("dreaming")

    vault = Path(args.vault)
    daily_dir = vault / "_agent" / "insights" / "daily"
    if not daily_dir.is_dir():
        log.error("daily dir not found: %s", daily_dir)
        return 1

    cutoff = dt.date.today() - dt.timedelta(days=args.lookback_days)
    log.info("dreaming: scanning daily-notes since %s", cutoff)

    tag_count: Counter[str] = Counter()
    tag_sources: dict[str, list[str]] = {}

    for note in sorted(daily_dir.glob("*.md")):
        try:
            note_date = dt.date.fromisoformat(note.stem)
        except ValueError:
            log.debug("skipping non-date file: %s", note.name)
            continue
        if note_date < cutoff:
            continue

        text = note.read_text(encoding="utf-8", errors="replace")
        for tag in set(extract_tags(text)):
            tag_count[tag] += 1
            tag_sources.setdefault(tag, []).append(str(note.relative_to(vault)))

    # Promotion candidates
    promote = [(t, n) for t, n in tag_count.items()
               if n >= args.recurrence_threshold
               and n < args.major_threshold]
    major = [(t, n) for t, n in tag_count.items()
             if n >= args.major_threshold]

    log.info("found %d minor-promotion candidates, %d major-canonisation",
             len(promote), len(major))

    if args.dry_run:
        for t, n in sorted(promote, key=lambda x: -x[1]):
            print(f"  PROMOTE  {n:3d}× {t!r}")
        for t, n in sorted(major, key=lambda x: -x[1]):
            print(f"  MAJOR    {n:3d}× {t!r}  (D-022 host-consult)")
        return 0

    # Write the dreaming report for this run
    report_dir = vault / "_agent" / "insights" / "general"
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = report_dir / f"dreaming-{dt.date.today().isoformat()}.md"

    lines = [
        "---",
        f"title: Dreaming-cron report {dt.date.today().isoformat()}",
        "kind: dreaming-report",
        "audience: dyrne-self",
        f"lookback-days: {args.lookback_days}",
        f"recurrence-threshold: {args.recurrence_threshold}",
        f"major-threshold: {args.major_threshold}",
        "---",
        "",
        "# Dreaming-cron report",
        "",
        f"Scanned daily-notes from {cutoff} to "
        f"{dt.date.today().isoformat()}.",
        "",
        "## Minor-promotion candidates (autonomous)",
        "",
    ]
    if not promote:
        lines.append("_(none above threshold this run)_")
    for tag, n in sorted(promote, key=lambda x: -x[1]):
        lines.append(f"- **{tag}** — {n}× across "
                     f"{len(set(tag_sources[tag]))} day(s)")
        for s in tag_sources[tag][:5]:
            lines.append(f"  - {s}")

    lines.append("")
    lines.append("## Major-canonisation candidates (D-022 host-consult)")
    lines.append("")
    if not major:
        lines.append("_(none above major threshold)_")
    for tag, n in sorted(major, key=lambda x: -x[1]):
        lines.append(f"- **{tag}** — {n}× across "
                     f"{len(set(tag_sources[tag]))} day(s) "
                     f"— **flag for host-consult**")

    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("*Generated by dreaming.py per D-054b separate-scheduled. "
                 "GC-002: no source deletion. D-022: minor promotions are "
                 "candidates for her review; major canonisation requires "
                 "host-consult.*")

    report_path.write_text("\n".join(lines), encoding="utf-8")
    log.info("wrote dreaming report: %s", report_path)
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
