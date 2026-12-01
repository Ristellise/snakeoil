# SnakeOil

## What

SnakeOil is a cross-platform RPG Maker VX Ace (RGSS3 / Ruby 1.9) runtime written in Python. It reads `.rgss3a` archives and `.rvdata2` data files directly, transpiles the game's Ruby scripts into Python using `tree-sitter-ruby`, and runs them on a PySDL2 rendering, audio, and input engine.

## Why

RPG Maker VX Ace games are locked to a closed, Windows-only runtime (`RGSS301.dll`) and often bundle Windows-specific `.dll` extensions. Running them on Linux or modern systems typically requires Wine or full C++ engine reimplementations, and debugging script bugs inside a binary `Scripts.rvdata2` blob is painful.

By transpiling the Ruby scripts to readable Python and providing a Python implementation of the Ruby 1.9 stdlib and RGSS3 API (`Graphics`, `Input`, `Audio`, `Sprite`, `Bitmap`, `Viewport`, `Window`, `Plane`, `Tilemap`, `Font`, `Table`, `Marshal`, `Fiber`), games run natively in Python with full stack traces, state snapshots, and deterministic input replay when something goes wrong.

## How

### 1. Install

Requires **Python 3.14+** and **[uv](https://docs.astral.sh/uv/)**:

```bash
git clone <repo-url>
cd SnakeOil
uv sync
```

### 2. Run a Game

Pass any RPG Maker game folder, `.rgss3a` archive, or `Game.exe` path. On first run, SnakeOil automatically extracts `Data/Scripts.rvdata2`, transpiles the Ruby scripts into `<game_dir>/.snakeoil/`, downloads and unpacks the RPG Maker VX Ace RTP into `.rtp/RPGVXAce/` if the game's `Game.ini` requires it, and launches the game:

```bash
# Run a game folder or archive (drag-and-drop supported)
.venv/bin/python main.py "/path/to/My Game"

# Run with optional visual & QoL enhancements (ao, shadows, upscale, turbo, zoom)
.venv/bin/python main.py "/path/to/My Game" --mods
.venv/bin/python main.py --list-mods

# Force re-extraction and re-transpilation of scripts
.venv/bin/python main.py "/path/to/My Game" --rebuild

# Pre-download and unpack the RPGVXAce RTP into .rtp/RPGVXAce
.venv/bin/python main.py --download-rtp

# Render an entire map (1:1 full pixel resolution) to a PNG
.venv/bin/python main.py "/path/to/My Game" --render-map 3 map003.png

# Boot directly onto a specific map and (x, y) coordinate
.venv/bin/python main.py "/path/to/My Game" --teleport 3,13,12

# Extract and transpile only (without opening a window)
.venv/bin/python main.py "/path/to/My Game" --transpile-only

# List games discovered under tests/
.venv/bin/python main.py --list-games
```

### 3. Crash Reproduction & TAS

If an unhandled exception occurs during gameplay, SnakeOil automatically saves four artifacts in the working directory:
- `crash.log` — full stack trace, local variables, and current map/event/player state
- `crash_frame.png` — screenshot of the last frame drawn
- `crash_repro.txt` — deterministic TAS input + RNG seed script to replay the session from boot
- `crash_state.bin` — serialized `$game_*` state snapshot

```bash
# Replay a recorded TAS script or crash reproduction
.venv/bin/python main.py "/path/to/My Game" --tas crash_repro.txt

# Boot directly into Scene_Map from a saved crash state snapshot
.venv/bin/python main.py "/path/to/My Game" --load-state crash_state.bin
```

### 4. Run Tests

```bash
.venv/bin/python tools/conformance.py
.venv/bin/python tools/misc_test.py
.venv/bin/python tools/fiber_test.py
.venv/bin/python tools/marshal_test.py
```

## License

Licensed under the [Apache License, Version 2.0](LICENSE).

## Agent Disclaimer

This project was built and iterated on heavily with AI coding agents. If you are using a coding agent to contribute or debug a game, point it at [`AGENTS.md`](AGENTS.md) first.
