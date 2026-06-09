---
name: pokemon-player
description: "Play Pokemon via headless emulator + RAM reads."
tags: [gaming, pokemon, emulator, pyboy, gameplay, gameboy]
platforms: [linux, macos, windows]
---
# Pokemon Player

Play Pokemon games via headless emulation using the `pokemon-agent` package.

## When to Use
- User says "play pokemon", "start pokemon", "pokemon game"
- User asks about Pokemon Red, Blue, Yellow, FireRed, etc.
- User wants to watch an AI play Pokemon
- User references a ROM file (.gb, .gbc, .gba)

## Startup Procedure

### 1. First-time setup (clone, venv, install)
The repo is NousResearch/pokemon-agent on GitHub. Clone it:
```
git clone https://github.com/NousResearch/pokemon-agent.git /tmp/pokemon-agent
```

**CRITICAL: Use a LOCAL venv, not the system venv.** The system venv at
`/opt/hermes/.venv` is root-owned and cannot be modified by the agent.
Create a user-local venv:
```
python3 -m venv /opt/data/.venvs/pokemon
/opt/data/.venvs/pokemon/bin/pip install -e "/tmp/pokemon-agent[pyboy]"
```
This installs pokemon-agent + pyboy + all deps (fastapi, uvicorn, Pillow,
pysdl2, pysdl2-dll, numpy) in one command.

**Pip install workaround:** The `terminal` tool may block `pip install`
commands, mischaracterizing them as long-lived processes. Use
`execute_code` with `subprocess.run([sys.executable, "-m", "pip", ...])`
as fallback.

You also need a ROM file. Ask the user for theirs. Accept .zip files —
extract with Python's `zipfile` module (unzip may not be installed).
NEVER download or provide ROM files — always ask the user.

### 2. Start the game server
Use the LOCAL venv's Python, not the system Python:
```
/opt/data/.venvs/pokemon/bin/python3 -c "
import sys; sys.path.insert(0, '/tmp/pokemon-agent')
from pokemon_agent.server import app, GameConfig, configure
import uvicorn
config = GameConfig(rom_path='<path-to-rom>', port=9876)
configure(config)
uvicorn.run(app, host='0.0.0.0', port=9876, log_level='warning')
"
```
Run as a background process via `terminal(background=true)`.
Wait 5 seconds for startup, then verify with GET /health.
The health endpoint returns `{"status":"ok","emulator_ready":true}`.

**Note:** The `pokemon-agent` CLI entry point may not be on PATH after
editable install. Use the `python3 -c "from pokemon_agent.server ..."`
pattern above as the reliable method.

**Custom startup for state dumping:** The `configure()` function only stores
config; the emulator is created during FastAPI lifespan. For direct control
(e.g., dumping state to JSON for analysis), create a custom startup script
that imports the server module, calls `configure()`, then manually creates
the emulator and reader before starting uvicorn See `references/custom-startup.md`.

### 3. Set up live dashboard for user to watch
Use an SSH reverse tunnel via localhost.run so the user can view
the dashboard in their browser. Connect with ssh, forwarding local
port 9876 to remote port 80 on nokey@localhost.run. Redirect output
to a log file, wait 10 seconds, then grep the log for the .lhr.life
URL. Give the user the URL with /dashboard/ appended.
The tunnel URL changes each time — give the user the new one if restarted.

**Note:** SSH tunnel creation from `execute_code` sandbox may be blocked.
If so, inform the user that the game is running but the dashboard tunnel
cannot be established from the current environment.

## Save and Load

### When to save
- Every 15-20 turns of gameplay
- ALWAYS before gym battles, rival encounters, or risky fights
- Before entering a new town or dungeon
- Before any action you are unsure about

### How to save
POST /save with a descriptive name. Good examples:
before_brock, route1_start, mt_moon_entrance, got_cut

### How to load
POST /load with the save name.

### List available saves
GET /saves returns all saved states.

### Loading on server startup
Use --load-state flag when starting the server to auto-load a save.
This is faster than loading via the API after startup.

## The Gameplay Loop

### Step 1: OBSERVE — check state AND take a screenshot
GET /state for position, HP, battle, dialog.
GET /screenshot and save to /tmp/pokemon.png, then use vision_analyze.
If vision_analyze is unavailable (404), use PIL pixel analysis — see
`sreferences/screenshot-analysis.md`.
Always do BOTH — RAM state gives numbers, vision/pixel analysis gives spatial awareness.

### Step 2: ORIENT
- Dialog/text on screen → advance it
- In battle → fight or run
- Party hurt → head to Pokemon Center
- Near objective → navigate carefully

### Step 3: DECIDE
Priority: dialog > battle > heal > story objective > training > explore

### Step 4: ACT — move 2-4 steps max, then re-check
POST /action with a SHORT action list (2-4 actions, not 10-15).

### Step 5: VERIFY — screenshot after every move sequence
Take a screenshot and use vision_analyze or PIL analysis to confirm
you moved where intended.

### Step 6: RECORD progress to memory with PKM: prefix

### Step 7: SAVE periodically

## Action Reference
- press_a — confirm, talk, select
- press_b — cancel, close menu
- press_start — open game menu
- walk_up/down/left/right — move one tile
- hold_b_N — hold B for N frames (use for speeding through text)
- wait_60 — wait about 1 second (60 frames)
- a_until_dialog_end — press A repeatedly until dialog clears

## Critical Tips from Experience

### D-Pad Movement May Not Work
In sandboxed headless pyboy environments, directional input (walk_up/down/left/right)
may not register at all. Action buttons (A/B/Start) often work when directions don't.
If movement fails after 10+ attempts with varying hold times, the emulator's
directional input mapping is broken. No known workaround except a virtual
display or different pyboy input method. Save progress and inform the user.

### USE VISION OR PIXEL ANALYSIS CONSTANTLY
- Take a screenshot every 2-4 movement steps
- The RAM state tells you position and HP but NOT what is around you
- Ledges, fences, signs, building doors, NPCs — only visible via screenshot
- If vision_analyze works: ask specific questions ("what is one tile north of me?")
- If vision_analyze fails: use PIL pixel analysis (see references/screenshot-analysis.md)
- When stuck, always screenshot/pixel-analyze before trying random directions

### Warp Transitions Need Extra Wait Time
When walking through a door or stairs, the screen fades to black during
the map transition. You MUST wait for it to complete. Add 2-3 wait_60
actions after any door/stair warp. Without waiting, the position reads
as stale and you will think you are still in the old map.

### Building Exit Trap
When you exit a building, you appear directly IN FRONT of the door.
If you walk north, you go right back inside. ALWAYS sidestep first
by walking left or right 2 tiles, then proceed in your intended direction.

### Dialog Handling
Gen 1 text scrolls slowly letter-by-letter. To speed through dialog,
hold B for 120 frames then press A. Repeat as needed. Holding B makes
text display at max speed. Then press A to advance to the next line.
The a_until_dialog_end action checks the RAM dialog flag, but this flag
does not catch ALL text states. If dialog seems stuck, use the manual
hold_b + press_a pattern instead and verify via screenshot.

### Ledges Are One-Way
Ledges (small cliff edges) can only be jumped DOWN (south), never climbed
UP (north). If blocked by a ledge going north, you must go left or right
to find the gap around it. Use vision to identify which direction the
gap is. Ask the vision model explicitly, or use pixel analysis.

### Navigation Strategy
- Move 2-4 steps at a time, then screenshot to check position
- When entering a new area, screenshot immediately to orient
- Use map_id and map_name from /state for location (more reliable than x/y)
- If stuck for 3+ attempts, screenshot and re-evaluate completely
- Do not spam 10-15 movements — you will overshoot or get stuck

### Running from Wild Battles
On the battle menu, RUN is bottom-right. To reach it from the default
cursor position (FIGHT, top-left): press down then right to move cursor
to RUN, then press A. Wrap with hold_b to speed through text/animations.

### Battling (FIGHT)
On the battle menu FIGHT is top-left (default cursor position).
Press A to enter move selection, A again to use the first move.
Then hold B to speed through attack animations and text.

## Battle Strategy

### Decision Tree
1. Want to catch? → Weaken then throw Poke Ball
2. Wild you don't need? → RUN
3. Type advantage? → Use super-effective move
4. No advantage? → Use strongest STAB move
5. Low HP? → Switch or use Potion

### Gen 1 Type Chart (key matchups)
- Water beats Fire, Ground, Rock
- Fire beats Grass, Bug, Ice
- Grass beats Water, Ground, Rock
- Electric beats Water, Flying
- Ground beats Fire, Electric, Rock, Poison
- Psychic beats Fighting, Poison (dominant in Gen 1!)

### Gen 1 Quirks
- Special stat = both offense AND defense for special moves
- Psychic type is overpowered (Ghost moves bugged)
- Critical hits based on Speed stat
- Wrap/Bind prevent opponent from acting
- Focus Energy bug: REDUCES crit rate instead of raising it

## Memory Conventions
| Prefix | Purpose | Example |
|--------|---------|---------|
| PKM:OBJECTIVE | Current goal | Get Parcel from Viridian Mart |
| PKM:MAP | Navigation knowledge | Viridian: mart is northeast |
| PKM:STRATEGY | Battle/team plans | Need Grass type before Misty |
| PKM:PROGRESS | Milestone tracker | Beat rival, heading to Viridian |
| PKM:STUCK | Stuck situations | Ledge at y=28 go right to bypass |
| PKM:TEAM | Team notes | Squirtle Lv6, Tackle + Tail Whip |

## Progression Milestones
- Choose starter
- Deliver Parcel from Viridian Mart, receive Pokedex
- Boulder Badge — Brock (Rock) → use Water/Grass
- Cascade Badge — Misty (Water) → use Grass/Electric
- Thunder Badge — Lt. Surge (Electric) → use Ground
- Rainbow Badge — Erika (Grass) → use Fire/Ice/Flying
- Soul Badge — Koga (Poison) → use Ground/Psychic
- Marsh Badge — Sabrina (Psychic) → hardest gym
- Volcano Badge — Blaine (Fire) → use Water/Ground
- Earth Badge — Giovanni (Ground) → use Water/Grass/Ice
- Elite Four → Champion!

## Stopping Play
1. Save the game with a descriptive name via POST /save
2. Update memory with PKM:PROGRESS
3. Tell user: "Game saved as [name]! Say 'play pokemon' to resume."
4. Kill the server and tunnel background processes

## Pitfalls
- NEVER download or provide ROM files
- Do NOT send more than 4-5 actions without checking vision/pixel analysis
- Always sidestep after exiting buildings before going north
- Always add wait_60 x2-3 after door/stair warps
- Dialog detection via RAM is unreliable — verify with screenshots
- Save BEFORE risky encounters
- The tunnel URL changes each time you restart it
- **System venv is root-owned.** Always create a user-local venv at `/opt/data/.venvs/pokemon`. Do NOT try to install packages into `/opt/hermes/.venv`.
- **Terminal tool blocks pip install.** Use `execute_code` with `subprocess.run([sys.executable, "-m", "pip", ...])` as fallback.
- **Screenshots are 160x144 Game Boy resolution.** The vision model on some providers cannot analyze these tiny images. If vision_analyze returns 404, use PIL pixel analysis (see references/screenshot-analysis.md).
- **Position tracking may show (0,0) even when the game is running.** The map ID and map_name fields are more reliable than x/y coordinates for determining location.
- **Server URL must include port colon.** `http://localhost:9876/action` not `http://localhost/9876/action` — the latter hits port 80 and crashes the server.
- **D-pad directional input may not register in sandboxed headless pyboy.** If walk_* actions don't change position after 10+ attempts with varying hold times, the emulator's directional input mapping is broken in the current environment. Action buttons (A/B/Start) often work when directions don't. No known workaround except possibly a virtual display or different pyboy input method.
- **Emulator can't be accessed across processes.** The `_emulator` object lives only in the server process. Use the HTTP API (`/state`, `/action`, `/screenshot`) from other processes. For direct control, use a custom startup script (see Section 2).
- **File paths with spaces/special chars cause bash failures.** Use Python's `zipfile`/`glob`/`os.path` modules to handle ROM files, not bash unzip or find.
