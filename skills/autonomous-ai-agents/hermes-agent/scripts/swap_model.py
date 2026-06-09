#!/usr/bin/env python3
"""Quick model swap for Hermes config.yaml.

Usage:
    swap_model.py <model_id>           # Swap to specified model
    swap_model.py --restore            # Restore from backup
    swap_model.py --show               # Show current model

Examples:
    swap_model.py venice/uncensored:free
    swap_model.py openrouter/owl-alpha
    swap_model.py --restore
"""

import sys
import re
from pathlib import Path
from shutil import copy2

CONFIG_PATH = Path("/opt/data/config.yaml")
BACKUP_PATH = CONFIG_PATH.with_suffix(".yaml.bak")
MODEL_RE = re.compile(r'^(  default:\s*)(.+?)(\s*)$')

def get_current(content):
    for line in content.splitlines():
        m = MODEL_RE.match(line)
        if m:
            return m.group(2).strip()
    return "(unknown)"

def swap(model_id):
    content = CONFIG_PATH.read_text()
    old = get_current(content)
    new_lines = []
    for line in content.splitlines():
        m = MODEL_RE.match(line)
        if m:
            line = f"  default: {model_id}"
        new_lines.append(line)
    copy2(CONFIG_PATH, BACKUP_PATH)
    CONFIG_PATH.write_text("\n".join(new_lines) + "\n")
    print(f"Swapped: {old} -> {model_id}")
    print("Takes effect on next session (/reset or new conversation)")

def restore():
    if not BACKUP_PATH.exists():
        print("No backup found")
        sys.exit(1)
    copy2(BACKUP_PATH, CONFIG_PATH)
    content = CONFIG_PATH.read_text()
    print(f"Restored: {get_current(content)}")

def show():
    content = CONFIG_PATH.read_text()
    print(f"Current: {get_current(content)}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "--restore":
        restore()
    elif cmd == "--show":
        show()
    elif cmd.startswith("-"):
        print(__doc__)
        sys.exit(1)
    else:
        swap(cmd)
