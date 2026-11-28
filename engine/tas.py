"""TAS (Tool-Assisted) input playback for automated crash reproduction.

Reads a script file (default: ``tas.txt``) and replays keyboard input
frame-by-frame, replacing real Win32/SDL2 input. This lets you automate
crash reproduction without manually pressing keys.

Activate with ``--tas`` (or ``--tas path/to/script.txt``) on the command line.

Script format (one command per line, ``#`` for comments)::

    wait <N>        Wait N frames (no input)
    press <key>     Trigger key for 1 frame
    tap <key>       Press key for 2 frames (ensures trigger registers)
    hold <key> <N>  Hold key for N frames
    release <key>   Release a held key early

Keys (case-insensitive): DOWN UP LEFT RIGHT A B C X Y Z L R
SHIFT CTRL ALT F5 F6 F7 F8 F9

Example::

    wait 60          # let title screen load
    press C          # new game
    wait 60
    hold DOWN 120    # walk down 2 seconds
    press C          # talk / select
"""

from __future__ import annotations

import sys
from typing import Any


class TASPlayer:
    """Parses a TAS script and replays it into ``Input`` class state each frame."""

    def __init__(self, script_path: str = "tas.txt") -> None:
        self._script_path = script_path
        # frame -> list of (action, key) events, sorted: releases before presses
        self._timeline: dict[int, list[tuple[str, str]]] = {}
        self._frame: int = 0
        self._held: set[str] = set()
        self._hold_frames: dict[str, int] = {}
        self._max_frame: int = 0
        self._finished = False
        self._parse(script_path)

    def _parse(self, path: str) -> None:
        """Parse the script file into a timeline of press/release events."""
        frame = 0
        try:
            with open(path, encoding="utf-8") as f:
                lines = f.readlines()
        except FileNotFoundError:
            print(f"[TAS] ERROR: script file not found: {path}", file=sys.stderr)
            sys.exit(1)

        for lineno, raw in enumerate(lines, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            cmd = parts[0].lower()

            try:
                if cmd == "wait":
                    frame += int(parts[1])
                elif cmd == "down":
                    # 0-duration event: press key on current frame without advancing frame
                    self._add_event(frame, "press", parts[1].upper())
                elif cmd == "up":
                    # 0-duration event: release key on current frame without advancing frame
                    self._add_event(frame, "release", parts[1].upper())
                elif cmd == "press":
                    key = parts[1].upper()
                    self._add_event(frame, "press", key)
                    self._add_event(frame + 1, "release", key)
                    frame += 1
                elif cmd == "tap":
                    key = parts[1].upper()
                    self._add_event(frame, "press", key)
                    self._add_event(frame + 2, "release", key)
                    frame += 2
                elif cmd == "hold":
                    key = parts[1].upper()
                    n = int(parts[2])
                    self._add_event(frame, "press", key)
                    self._add_event(frame + n, "release", key)
                    frame += n
                elif cmd == "release":
                    key = parts[1].upper()
                    self._add_event(frame, "release", key)
                    frame += 1
                elif cmd in ("screenshot", "snap"):
                    filepath = raw.strip().split(None, 1)[1]
                    self._add_event(frame, "screenshot", filepath)
                elif cmd in ("exit", "quit"):
                    self._add_event(frame, "exit", "")
                elif cmd == "seed":
                    if frame == 0:
                        # Apply initial RNG seed BEFORE game scripts load so
                        # startup rand() calls match live gameplay bit-for-bit!
                        from engine.ruby.functions import set_initial_seed

                        set_initial_seed(int(parts[1]))
                        print(f"[TAS] pre-boot seed {parts[1]}", file=sys.stderr)
                    else:
                        self._add_event(frame, "seed", parts[1])
                elif cmd in ("teleport", "tp"):
                    # teleport <map_id> <x> <y> [dir]
                    mid = int(parts[1])
                    tx = int(parts[2])
                    ty = int(parts[3])
                    tdir = int(parts[4]) if len(parts) > 4 else 2
                    self._add_event(frame, "teleport", f"{mid},{tx},{ty},{tdir}")
                else:
                    print(
                        f"[TAS] WARNING: unknown command '{cmd}' "
                        f"at line {lineno}, ignoring",
                        file=sys.stderr,
                    )
            except (IndexError, ValueError) as e:
                print(
                    f"[TAS] ERROR: parse error at line {lineno}: {e}",
                    file=sys.stderr,
                )
                sys.exit(1)

        self._max_frame = frame
        print(
            f"[TAS] Loaded {path}: {self._max_frame} frames, "
            f"{len(self._timeline)} event frames",
            file=sys.stderr,
        )

    def _add_event(self, frame: int, action: str, key: str) -> None:
        """Add an event to the timeline."""
        self._timeline.setdefault(frame, []).append((action, key))

    def update(self) -> None:
        """Advance one frame through ``Input._apply_and_record_symbols``."""
        from engine.core.input import Input

        retrigger_syms: set[str] = set()
        was_held = set(self._held)

        # Process events for this frame (releases before presses so a
        # press on the same frame as a release re-triggers identically)
        events = self._timeline.get(self._frame, [])
        released_this_frame: set[str] = set()
        for action, key in sorted(events, key=lambda e: 0 if e[0] == "release" else 1):
            if action == "press" and key not in self._held:
                self._held.add(key)
                if key in was_held and key in released_this_frame:
                    retrigger_syms.add(key)
                print(f"[TAS] frame {self._frame}: press {key}", file=sys.stderr)
            elif action == "release":
                self._held.discard(key)
                released_this_frame.add(key)
            elif action == "screenshot":
                from engine.core.graphics import Graphics

                print(f"[TAS] frame {self._frame}: screenshot {key}", file=sys.stderr)
                Graphics.save_screenshot(key)
            elif action == "exit":
                from engine.core.graphics import Graphics

                print(f"[TAS] frame {self._frame}: exit requested", file=sys.stderr)
                Graphics.request_exit()
            elif action == "seed":
                from engine.ruby.functions import set_initial_seed

                set_initial_seed(int(key))
                print(f"[TAS] frame {self._frame}: seed {key}", file=sys.stderr)
            elif action == "teleport":
                from engine.ruby import g

                mid, tx, ty, tdir = (int(v) for v in key.split(","))
                print(
                    f"[TAS] frame {self._frame}: teleport map={mid} ({tx}, {ty}) dir={tdir}",
                    file=sys.stderr,
                )
                if getattr(g, "game_player", None) is not None and getattr(g, "game_map", None) is not None:
                    g.game_player.reserve_transfer(mid, tx, ty, tdir)
                    g.game_player.perform_transfer()

        # Delegate press/trigger/repeat/history to the exact unified state machine
        Input._apply_and_record_symbols(set(self._held), retrigger_syms)

        if self._frame >= self._max_frame and not self._finished:
            self._finished = True
            print("[TAS] Script finished — no more input", file=sys.stderr)

        self._frame += 1
