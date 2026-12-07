"""RGSS Input: keyboard state and key constants.

Per the RGSS3 manual, input is "managed by symbols rather than button
numbers." Scripts call ``Input.press?(:C)``, ``Input.trigger?(:B)``, etc.
The constants ``Input::DOWN``, ``Input::C``, etc. are symbols.

This module maps those symbols to SDL2 keycodes and tracks held/triggered
state. ``Input.dir4`` / ``Input.dir8`` return numpad-style direction codes.
"""

from __future__ import annotations

from collections import UserString
from typing import Any

import sdl2
import sdl2.ext

from engine.ruby.metaprogramming import RubyClassMeta

# Win32 GetAsyncKeyState for OS-level key detection (debug)
try:
    import ctypes

    _user32 = ctypes.windll.user32
    _GetAsyncKeyState = _user32.GetAsyncKeyState
    _GetAsyncKeyState.argtypes = [ctypes.c_int]
    _GetAsyncKeyState.restype = ctypes.c_short

    # Win32 VK codes for all RGSS3 symbols
    _WIN32_VK = {
        "DOWN": 0x28,      # VK_DOWN
        "UP": 0x26,        # VK_UP
        "LEFT": 0x25,      # VK_LEFT
        "RIGHT": 0x27,     # VK_RIGHT
        "A": 0x10,         # VK_SHIFT
        "B": 0x1B,         # VK_ESCAPE (also X)
        "C": 0x0D,         # VK_RETURN (also Z)
        "X": 0x58,         # VK_X
        "Y": 0x53,         # VK_S
        "Z": 0x5A,         # VK_Z
        "L": 0x51,         # VK_Q (also PageDown)
        "R": 0x57,         # VK_W (also PageUp)
        "SHIFT": 0x10,     # VK_SHIFT
        "CTRL": 0x11,      # VK_CONTROL
        "ALT": 0x12,       # VK_MENU
        "F5": 0x74,        # VK_F5
        "F6": 0x75,        # VK_F6
        "F7": 0x76,        # VK_F7
        "F8": 0x77,        # VK_F8
        "F9": 0x78,        # VK_F9
    }
    # Some symbols map to multiple VK codes (press if ANY is down)
    _WIN32_VK_MULTI = {
        "A": [0x10],              # Shift
        "B": [0x1B, 0x58],        # Escape, X
        "C": [0x0D, 0x5A, 0x20],  # Return, Z, Space
        "X": [0x58],              # X
        "Y": [0x53],              # S
        "Z": [0x5A],              # Z
        "L": [0x51, 0x22],        # Q, PageDown
        "R": [0x57, 0x21],        # W, PageUp
        "SHIFT": [0x10],          # Shift
        "CTRL": [0x11, 0xA2, 0xA3],  # Ctrl, LCtrl, RCtrl
        "ALT": [0x12, 0xA4, 0xA5],   # Alt, LAlt, RAlt
    }

    def _win32_pressed(sym: str) -> bool:
        # Check multi-VK first
        vks = _WIN32_VK_MULTI.get(sym)
        if vks:
            return any(_GetAsyncKeyState(vk) & 0x8000 for vk in vks)
        vk = _WIN32_VK.get(sym)
        if vk is None:
            return False
        return _GetAsyncKeyState(vk) & 0x8000 != 0

except Exception:
    _user32 = None

    def _win32_pressed(sym: str) -> bool:
        return False

# TAS player — when set (via set_tas), replaces real input with scripted input
_tas_player: Any = None


def set_tas(player: Any) -> None:
    """Enable TAS mode: inject scripted input instead of polling Win32/SDL2."""
    global _tas_player
    _tas_player = player
    Input._current_keys.clear()
    Input._triggered_keys.clear()
    Input._repeated_keys.clear()
    Input._hold_frames.clear()

    # Ignore physical keyboard/mouse SDL events so user input never interferes
    for ev_type in (
        sdl2.SDL_KEYDOWN,
        sdl2.SDL_KEYUP,
        sdl2.SDL_TEXTINPUT,
        sdl2.SDL_MOUSEMOTION,
        sdl2.SDL_MOUSEBUTTONDOWN,
        sdl2.SDL_MOUSEBUTTONUP,
        sdl2.SDL_MOUSEWHEEL,
    ):
        sdl2.SDL_EventState(ev_type, sdl2.SDL_IGNORE)

    # Append TAS notice to window title
    from . import _state

    if _state._window is not None:
        suffix = " — TAS enabled, keyboard/mouse inputs disabled"
        cur_title = getattr(_state._window, "title", "SnakeOil Engine")
        if suffix not in cur_title:
            _state._window.title = f"{cur_title}{suffix}"

# Symbol type from engine.ruby — used so :C / :B / :DOWN match.
# We accept any hashable as a key (symbols are strings after transpiling).


class Input(metaclass=RubyClassMeta):
    """RGSS Input module — keyboard state tracking via SDL2 events.

    All methods are static. Key state is tracked in class-level sets.
    """

    # --- Symbol constants (RGSS3) ---
    # Scripts reference these as Input::DOWN, Input::C, etc. The transpiler
    # turns :DOWN into a Symbol; here we define matching string constants so
    # Input.press?(Input.DOWN) and Input.press?("DOWN") both work.
    DOWN: str = "DOWN"
    LEFT: str = "LEFT"
    RIGHT: str = "RIGHT"
    UP: str = "UP"
    A: str = "A"
    B: str = "B"
    C: str = "C"
    X: str = "X"
    Y: str = "Y"
    Z: str = "Z"
    L: str = "L"
    R: str = "R"
    SHIFT: str = "SHIFT"
    CTRL: str = "CTRL"
    ALT: str = "ALT"
    F5: str = "F5"
    F6: str = "F6"
    F7: str = "F7"
    F8: str = "F8"
    F9: str = "F9"

    # --- Symbol -> set of SDL2 keycodes ---
    # A symbol may map to multiple keys (e.g. :C = C and Enter and Z).
    _KEY_MAP: dict[str, set[int]] = {
        "DOWN": {sdl2.SDLK_DOWN, sdl2.SDLK_s},
        "LEFT": {sdl2.SDLK_LEFT, sdl2.SDLK_a},
        "RIGHT": {sdl2.SDLK_RIGHT, sdl2.SDLK_d},
        "UP": {sdl2.SDLK_UP, sdl2.SDLK_w},
        "A": {sdl2.SDLK_LSHIFT, sdl2.SDLK_RSHIFT},
        "B": {sdl2.SDLK_x, sdl2.SDLK_ESCAPE},
        "C": {sdl2.SDLK_z, sdl2.SDLK_RETURN, sdl2.SDLK_SPACE},
        "X": {sdl2.SDLK_a},
        "Y": {sdl2.SDLK_s},
        "Z": {sdl2.SDLK_d},
        "L": {sdl2.SDLK_q, sdl2.SDLK_PAGEDOWN},
        "R": {sdl2.SDLK_w, sdl2.SDLK_PAGEUP},
        "SHIFT": {sdl2.SDLK_LSHIFT, sdl2.SDLK_RSHIFT},
        "CTRL": {sdl2.SDLK_LCTRL, sdl2.SDLK_RCTRL},
        "ALT": {sdl2.SDLK_LALT, sdl2.SDLK_RALT},
        "F5": {sdl2.SDLK_F5},
        "F6": {sdl2.SDLK_F6},
        "F7": {sdl2.SDLK_F7},
        "F8": {sdl2.SDLK_F8},
        "F9": {sdl2.SDLK_F9},
    }

    # Currently-held symbol names (e.g. "C", "DOWN", "A")
    _current_keys: set[str] = set()
    # Symbols pressed this frame (edge-triggered, cleared on next update)
    _triggered_keys: set[str] = set()
    # Symbols repeated this frame (trigger + auto-repeat while held)
    _repeated_keys: set[str] = set()
    # Frames each held symbol has been down (for auto-repeat timing)
    _hold_frames: dict[str, int] = {}
    # Physical SDL2 keycodes currently held across frames (SDL2 path)
    _sdl_down: set[int] = set()
    # Input history for deterministic crash reproduction:
    # list of (input_frame, "press" | "release", sym_name)
    _input_frame: int = 0
    _prev_syms: set[str] = set()
    _history: list[tuple[int, str, str]] = []

    @staticmethod
    def reset_state() -> None:
        """Reset all input tracking and history (used by tests / fresh sessions)."""
        Input._current_keys.clear()
        Input._triggered_keys.clear()
        Input._repeated_keys.clear()
        Input._hold_frames.clear()
        Input._sdl_down.clear()
        Input._input_frame = 0
        Input._prev_syms.clear()
        Input._history.clear()

    @staticmethod
    def _apply_and_record_symbols(
        held_syms: set[str],
        retrigger_syms: set[str] | None = None,
    ) -> None:
        """Unified symbol-level state machine shared by Win32, SDL2, and TAS."""
        retrig = (retrigger_syms or set()) & held_syms
        f = Input._input_frame

        # 1. Record exact frame-accurate transitions before mutating _prev_syms
        for sym in sorted(Input._prev_syms - held_syms):
            Input._history.append((f, "release", sym))
        for sym in sorted(retrig & Input._prev_syms):
            Input._history.append((f, "release", sym))
            Input._history.append((f, "press", sym))
        for sym in sorted(held_syms - Input._prev_syms):
            Input._history.append((f, "press", sym))
        Input._prev_syms = set(held_syms)
        Input._input_frame = f + 1

        # 2. Advance press / trigger / repeat / hold_frames identically on all paths
        Input._triggered_keys.clear()
        Input._repeated_keys.clear()

        for sym in list(Input._current_keys - held_syms):
            Input._current_keys.discard(sym)
            Input._hold_frames.pop(sym, None)
        for sym in retrig:
            Input._current_keys.discard(sym)
            Input._hold_frames.pop(sym, None)

        for sym in held_syms:
            if sym not in Input._current_keys:
                Input._current_keys.add(sym)
                Input._triggered_keys.add(sym)
                Input._repeated_keys.add(sym)
                Input._hold_frames[sym] = 1
            else:
                hf = Input._hold_frames.get(sym, 1) + 1
                Input._hold_frames[sym] = hf
                if hf >= 24 and (hf - 24) % 6 == 0:
                    Input._repeated_keys.add(sym)

    @staticmethod
    def export_tas_script(path: str = "crash_repro.txt") -> str:
        """Write a frame-accurate TAS script reproducing all inputs up to now."""
        from engine.ruby.functions import get_initial_seed

        lines = [
            "# Auto-generated frame-accurate crash reproduction TAS script",
            f"# Run with: .venv/bin/python main.py --tas {path}",
            f"seed {get_initial_seed()}",
        ]
        cur_frame = 0
        for ev_frame, action, sym in Input._history:
            if ev_frame > cur_frame:
                lines.append(f"wait {ev_frame - cur_frame}")
                cur_frame = ev_frame
            cmd = "down" if action == "press" else "up"
            lines.append(f"{cmd} {sym}")
        if Input._input_frame > cur_frame:
            lines.append(f"wait {Input._input_frame - cur_frame}")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        return path

    # --- Legacy RGSS integer button codes (used by Event Conditional Branch -> Button) ---
    _INT_TO_SYM: dict[int, str] = {
        2: "DOWN",
        4: "LEFT",
        6: "RIGHT",
        8: "UP",
        11: "A",
        12: "B",
        13: "C",
        14: "X",
        15: "Y",
        16: "Z",
        17: "L",
        18: "R",
        21: "SHIFT",
        22: "CTRL",
        23: "ALT",
        25: "F5",
        26: "F6",
        27: "F7",
        28: "F8",
        29: "F9",
    }

    @staticmethod
    def _normalize(sym: object) -> str:
        """Normalize a symbol, string, or legacy RGSS integer button code to a key name."""
        if isinstance(sym, int) and not isinstance(sym, bool):
            return Input._INT_TO_SYM.get(sym, "")
        if isinstance(sym, (str, UserString)):
            return sym.data if isinstance(sym, UserString) else sym
        # Symbol objects (from transpiler) — use their string form
        s = str(sym)
        # Symbols may transpile to "C" or ":C" — strip leading colon
        return s.lstrip(":")

    @staticmethod
    def update() -> None:
        """Poll key state and update trigger/repeat tracking.

        Uses Win32 GetAsyncKeyState on Windows, SDL2 events on Linux/macOS,
        or scripted TASPlayer events when ``--tas`` is active. All three
        feed ``Input._apply_and_record_symbols`` for bit-identical behavior.
        """
        if _tas_player is not None:
            _tas_player.update()
            # Still pump SDL2 events for window close
            for event in sdl2.ext.get_events():
                if event.type == sdl2.SDL_QUIT:
                    from engine.ruby.exceptions import RubySystemExit

                    raise RubySystemExit(0)
            return

        if _user32 is not None:
            new_pressed: set[str] = {
                sym for sym in Input._KEY_MAP if _win32_pressed(sym)
            }
            Input._apply_and_record_symbols(new_pressed)

            from engine import mods
            from engine.mods.runtime import handle_sdl_event

            has_mods = bool(mods.active_mods())
            for event in sdl2.ext.get_events():
                if event.type == sdl2.SDL_QUIT:
                    from engine.ruby.exceptions import RubySystemExit

                    raise RubySystemExit(0)
                if has_mods:
                    handle_sdl_event(event)
            return

        # --- SDL2 path ---
        from engine import mods

        has_mods = bool(mods.active_mods())
        events = sdl2.ext.get_events()
        Input._process_sdl_events(events, has_mods=has_mods)

    @staticmethod
    def _process_sdl_events(events: list[Any], *, has_mods: bool = False) -> None:
        """Process one frame of SDL2 events into the unified symbol state machine."""
        from engine.mods.runtime import handle_sdl_event

        frame_keydown_codes: set[int] = set()
        for event in events:
            if event.type == sdl2.SDL_QUIT:
                from engine.ruby.exceptions import RubySystemExit

                raise RubySystemExit(0)
            if has_mods:
                handle_sdl_event(event)
            if event.type == sdl2.SDL_KEYDOWN:
                if not getattr(event.key, "repeat", 0):
                    code = int(event.key.keysym.sym)
                    frame_keydown_codes.add(code)
                    Input._sdl_down.add(code)
            elif event.type == sdl2.SDL_KEYUP:
                code = int(event.key.keysym.sym)
                Input._sdl_down.discard(code)

        # Include frame_keydown_codes so a <16ms sub-frame tap (KEYDOWN + KEYUP
        # arriving in the same poll) still registers for 1 frame and is recorded!
        effective_codes = Input._sdl_down | frame_keydown_codes
        held_syms = {
            sym for sym, codes in Input._KEY_MAP.items() if codes & effective_codes
        }
        retrigger_syms = {
            sym
            for sym, codes in Input._KEY_MAP.items()
            if (codes & frame_keydown_codes) and (sym in Input._prev_syms)
        }
        Input._apply_and_record_symbols(held_syms, retrigger_syms)

    @staticmethod
    def press(sym: object) -> bool:
        """True if any key mapped to *sym* is currently held down."""
        return Input._normalize(sym) in Input._current_keys

    @staticmethod
    def trigger(sym: object) -> bool:
        """True if any key mapped to *sym* was pressed this frame."""
        return Input._normalize(sym) in Input._triggered_keys

    @staticmethod
    def repeat(sym: object) -> bool:
        """True if any key mapped to *sym* was pressed or auto-repeated."""
        return Input._normalize(sym) in Input._repeated_keys

    @staticmethod
    def dir4() -> int:
        """4-direction input as numpad code (2/4/6/8), or 0 if none."""
        vertical = Input.press("DOWN") - Input.press("UP")
        horizontal = Input.press("RIGHT") - Input.press("LEFT")
        if vertical < 0:
            return 8  # up
        if vertical > 0:
            return 2  # down
        if horizontal < 0:
            return 4  # left
        if horizontal > 0:
            return 6  # right
        return 0

    @staticmethod
    def dir8() -> int:
        """8-direction input as numpad code (1-9 except 5), or 0 if none."""
        down = Input.press("DOWN")
        up = Input.press("UP")
        left = Input.press("LEFT")
        right = Input.press("RIGHT")
        if down and left:
            return 1
        if down and right:
            return 3
        if up and left:
            return 7
        if up and right:
            return 9
        if down:
            return 2
        if up:
            return 8
        if left:
            return 4
        if right:
            return 6
        return 0
