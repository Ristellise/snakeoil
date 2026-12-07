"""RGSS3 entry point (``rgss_main``, ``rgss_stop``) and crash-bundle / savestate dump & reload."""

from __future__ import annotations

import os
from collections.abc import Callable
from typing import Any


def save_crash_state(path: str = "crash_state.bin") -> str | None:
    """Serialize live ``$game_*`` objects via ``Marshal.dump`` for crash inspection/reload."""
    import io

    from engine.ruby import Marshal, g
    from engine.ruby.hash import Hash

    state = Hash()
    for key in (
        "game_system",
        "game_timer",
        "game_message",
        "game_switches",
        "game_variables",
        "game_self_switches",
        "game_actors",
        "game_party",
        "game_troop",
        "game_map",
        "game_player",
        "savec",
    ):
        val = getattr(g, key, None)
        if val is None:
            continue
        try:
            probe = io.BytesIO()
            Marshal.dump(val, probe)
            state[key] = val
        except Exception:
            continue
    if not state:
        return None
    try:
        buf = io.BytesIO()
        Marshal.dump(state, buf)
        data = buf.getvalue()
        if not data:
            return None
        with open(path, "wb") as f:
            f.write(data)
        return path
    except Exception:
        return None


def load_crash_state(path: str, namespace: dict) -> bool:
    """Restore ``$game_*`` objects from a ``crash_state.bin`` file or ``.tar.gz`` crash bundle."""
    import io
    import tarfile

    from engine.ruby import Marshal, g

    if not os.path.isfile(path):
        return False
    if tarfile.is_tarfile(path):
        with tarfile.open(path, "r:*") as tf:
            member = None
            for m in tf.getmembers():
                if os.path.basename(m.name) == "crash_state.bin":
                    member = m
                    break
            if member is None:
                return False
            extracted = tf.extractfile(member)
            if extracted is None:
                return False
            state = Marshal.load(io.BytesIO(extracted.read()), namespace=namespace)
    else:
        with open(path, "rb") as f:
            state = Marshal.load(f, namespace=namespace)
    if isinstance(state, dict):
        for k, v in state.items():
            setattr(g, str(k), v)
        return True
    return False


def _next_crash_bundle_path(crash_dir: str = "crashes") -> str:
    """Return a unique timestamped ``crashes/crash_YYYYMMDD_HHMMSS.tar.gz`` path."""
    from datetime import datetime

    os.makedirs(crash_dir, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    candidate = os.path.join(crash_dir, f"crash_{stamp}.tar.gz")
    suffix = 1
    while os.path.exists(candidate):
        candidate = os.path.join(crash_dir, f"crash_{stamp}_{suffix}.tar.gz")
        suffix += 1
    return candidate


def rgss_main(func: Callable[[], Any]) -> None:
    """Ruby ``rgss_main`` — run the game's main block.

    On error, packages a self-contained timestamped crash bundle
    (``crashes/crash_YYYYMMDD_HHMMSS.tar.gz``) containing:
    1. Screenshot of the last frame drawn (``crash_frame.png``)
    2. Deterministic TAS input replay script (``crash_repro.txt``)
    3. Serialized Marshal game-state snapshot (``crash_state.bin``)
    4. Full stack trace + per-frame locals + game context (``crash.log``)
    """
    import tarfile
    import tempfile

    from .. import crash_log
    from ..core.graphics import Graphics
    from ..core.input import Input

    try:
        func()
    except SystemExit:
        raise
    except Exception as e:
        bundle_path = _next_crash_bundle_path()
        included: list[str] = []
        with tempfile.TemporaryDirectory(prefix="snakeoil_crash_") as tmpdir:
            shot_file = Graphics.save_crash_screenshot(
                os.path.join(tmpdir, "crash_frame.png")
            )
            repro_file = Input.export_tas_script(
                os.path.join(tmpdir, "crash_repro.txt")
            )
            state_file = save_crash_state(os.path.join(tmpdir, "crash_state.bin"))
            log_file = os.path.join(tmpdir, "crash.log")
            crash_log.log_exception(
                "rgss_main",
                e,
                screenshot_path="crash_frame.png" if shot_file else None,
                repro_path="crash_repro.txt" if repro_file else None,
                state_path="crash_state.bin" if state_file else None,
                log_path=log_file,
            )
            with tarfile.open(bundle_path, "w:gz") as tf:
                for p in (log_file, shot_file, repro_file, state_file):
                    if p and os.path.isfile(p):
                        arcname = os.path.basename(p)
                        tf.add(p, arcname=arcname)
                        included.append(arcname)
        print(
            f"\n*** RGSS Main error: {e} ***\n"
            f"  - Crash bundle: {bundle_path} ({', '.join(included)})\n"
            f"  - Resume state: --load-state {bundle_path}"
        )
        from engine.ruby.exceptions import RubySystemExit

        raise RubySystemExit(1) from e
    # Game ended normally — exit cleanly.
    from engine.ruby.exceptions import RubySystemExit

    raise RubySystemExit(0)


def rgss_stop() -> None:
    """Ruby ``rgss_stop`` — request the main loop to stop. No-op."""
    pass
