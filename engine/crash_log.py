"""Crash logging for the SnakeOil engine.

Writes errors to ``crash.log`` (and stderr) with timestamps, full tracebacks,
and local variables from each stack frame. Used by ``main.py`` (script load
failures) and ``rgss_main`` (runtime errors in the game loop).

The log is overwritten on each engine start so it always reflects the latest
run.
"""

from __future__ import annotations

import random
import sys
import traceback
from datetime import datetime
from types import TracebackType
from typing import Any

LOG_PATH = "crash.log"
_started = False

# Max characters to show for a single local variable's repr.
# Large objects (bitmaps, game state) would flood the log otherwise.
_MAX_REPR_LEN = 200
# Max number of locals to show per frame (skips noisy frames with many locals).
_MAX_LOCALS_PER_FRAME = 30

_LOG_STRINGS = [
    "Everyone~ Come inside~♥\nThis outfit is for publicity. Don't look at me like that.",
    "Ahhh... Onee-sama's ass really is amazing... I've been dreaming of being able to drink while looking at an amazing sight like this for a long time."
]

def start_log() -> None:
    """Reset crash-log session state (crash logs are created lazily only on error)."""
    global _started
    _started = False


def _ensure_log_started() -> None:
    global _started
    if not _started:
        _started = True
        with open(LOG_PATH, "w", encoding="utf-8") as f:
            f.write(f"=== SnakeOil crash log — {datetime.now():%Y-%m-%d %H:%M:%S} ===\n")


def _safe_repr(value: Any) -> str:
    """Repr a value, truncating long output and swallowing repr errors."""
    try:
        r = repr(value)
    except Exception as e:
        return f"<repr failed: {e!r}>"
    if len(r) > _MAX_REPR_LEN:
        r = r[:_MAX_REPR_LEN] + "…"
    return r


def _format_frame_locals(tb: TracebackType | None) -> str:
    """Build a string listing locals for each frame in the traceback.

    Skips frames with no locals or more than ``_MAX_LOCALS_PER_FRAME`` locals
    (to avoid flooding on huge namespace frames like the shared script scope).
    """
    lines: list[str] = []
    seen: set[int] = set()
    curr_tb = tb
    depth = 0
    while curr_tb is not None and depth < 50:
        frame = curr_tb.tb_frame
        lineno = curr_tb.tb_lineno
        curr_tb = curr_tb.tb_next
        fid = id(frame)
        if fid in seen:
            continue
        seen.add(fid)
        locs = frame.f_locals
        co = frame.f_code
        # Skip frames with too many locals — EXCEPT transpiled script
        # frames (filename starts with 'game_data' or is '<string>'),
        # which are the most useful for debugging.
        fname = co.co_filename
        is_transpiled = fname == "<string>" or fname.startswith("game_data")
        max_locals = 9999 if is_transpiled else _MAX_LOCALS_PER_FRAME
        if len(locs) <= max_locals and locs:
            lines.append(
                f"    [{co.co_filename}:{lineno}] {co.co_name} locals:"
            )
            for key in sorted(locs):
                # Skip dunder/private noise
                if key.startswith("__"):
                    continue
                val = locs[key]
                # In transpiled frames (shared namespace), skip modules and
                # bare functions — they're engine plumbing, not game state.
                # Keep data values (ints, strings, lists, objects).
                if is_transpiled:
                    import types as _types

                    if isinstance(val, _types.ModuleType):
                        continue
                    # Skip plain functions/classmethods (engine helpers)
                    if isinstance(val, _types.FunctionType) and not key.startswith(
                        ("$", "g.")
                    ):
                        continue
                    if isinstance(val, (classmethod, staticmethod)):
                        continue
                    # Skip _base_* reopen bases (engine plumbing)
                    if key.startswith("_base_"):
                        continue
                    # Skip classes (game classes are defined in namespace)
                    if isinstance(val, type):
                        continue
                lines.append(f"        {key} = {_safe_repr(val)}")
        depth += 1
    return "\n".join(lines) if lines else ""


def _format_game_context(
    screenshot_path: str | None,
    repro_path: str | None,
    state_path: str | None,
) -> str:
    """Summarize engine frame count, active scene/map/event, and crash artifacts."""
    from .core import _state
    from .ruby import g

    info: list[str] = [f"    frame_count = {_state._frame_count}"]
    try:
        if g.game_map is not None:
            info.append(f"    map_id = {g.game_map.map_id()}")
            interp = g.game_map.interpreter()
            if interp is not None:
                info.append(f"    active_event_id = {interp.event_id()}")
        if g.game_player is not None:
            info.append(f"    player_pos = ({g.game_player.x()}, {g.game_player.y()})")
    except Exception:
        pass
    if screenshot_path:
        info.append(f"    screenshot = {screenshot_path}")
    if repro_path:
        info.append(f"    tas_repro = {repro_path}")
    if state_path:
        info.append(f"    save_state = {state_path}")
    return "\n".join(info)


def log_exception(
    context: str,
    exc: BaseException,
    *,
    to_stderr: bool = True,
    screenshot_path: str | None = None,
    repro_path: str | None = None,
    state_path: str | None = None,
    log_path: str | None = None,
) -> None:
    """Log an exception with full traceback, game context, and frame locals.

    *context* is a short label (e.g. ``"load 005_DataManager.py"``).
    When *log_path* is given, writes a self-contained log file to that path
    instead of appending to the global ``crash.log``.
    """
    tb_str = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
    ctx_str = _format_game_context(screenshot_path, repro_path, state_path)
    locals_str = _format_frame_locals(exc.__traceback__)
    entry = f"\n--- [{datetime.now():%H:%M:%S}] {context} ---\n{tb_str}"
    entry += f"\n{random.choice(_LOG_STRINGS)}\n"
    if ctx_str:
        entry += f"\n  Crash context & artifacts:\n{ctx_str}\n"
    if locals_str:
        entry += f"\n  Frame locals:\n{locals_str}\n"
    if log_path is not None:
        header = f"=== SnakeOil crash log — {datetime.now():%Y-%m-%d %H:%M:%S} ===\n"
        with open(log_path, "w", encoding="utf-8") as f:
            f.write(header + entry)
    else:
        _ensure_log_started()
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(entry)
    if to_stderr:
        sys.stderr.write(entry)


def log_message(msg: str, *, to_stderr: bool = False) -> None:
    """Log a plain message line."""
    _ensure_log_started()
    line = f"[{datetime.now():%H:%M:%S}] {msg}\n"
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(line)
    if to_stderr:
        sys.stderr.write(line)
