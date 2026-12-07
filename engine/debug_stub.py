"""Debug logging for stubbed/no-op functions.

Usage::

    from engine.debug_stub import stub_log

    class Sound:
        @staticmethod
        @stub_log
        def play_cursor():
            pass

Every call to a decorated function appends a line to ``debug_stub.log``
with a timestamp, the function's qualified name, and the arguments.

The log file is truncated on engine start (see :func:`reset_log`).
"""

from __future__ import annotations

import functools
import inspect
import time
from collections import UserString
from collections.abc import Callable
from pathlib import Path
from typing import Any

_LOG_PATH = Path("debug_stub.log")
_enabled = bool(int(__import__("os").environ.get("SNAKEOIL_STUB_LOG", "0")))


def reset_log() -> None:
    """Truncate the stub log when ``SNAKEOIL_STUB_LOG=1`` is enabled."""
    if _enabled:
        _LOG_PATH.write_text("", encoding="utf-8")


def _log_call(name: str, args: tuple, kwargs: dict) -> None:
    if not _enabled:
        return
    ts = time.strftime("%H:%M:%S")
    parts: list[str] = []
    for a in args:
        parts.append(_fmt_arg(a))
    for k, v in kwargs.items():
        parts.append(f"{k}={_fmt_arg(v)}")
    line = f"[{ts}] {name}({', '.join(parts)})"
    with _LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def _fmt_arg(val: Any, depth: int = 0) -> str:
    if depth > 2:
        return "..."
    if isinstance(val, (str, UserString)):
        if len(val) > 40:
            return repr(str(val)[:37] + "...")
        return repr(str(val))
    if isinstance(val, (int, float, bool, type(None))):
        return repr(val)
    if isinstance(val, (list, tuple)):
        items = [_fmt_arg(v, depth + 1) for v in val[:4]]
        suffix = ", ..." if len(val) > 4 else ""
        return f"[{', '.join(items)}{suffix}]"
    if isinstance(val, dict):
        items = [f"{_fmt_arg(k, depth+1)}=>{_fmt_arg(v, depth+1)}" for k, v in list(val.items())[:4]]
        suffix = ", ..." if len(val) > 4 else ""
        return f"{{{', '.join(items)}{suffix}}}"
    return type(val).__name__


def stub_log(func: Callable) -> Callable:
    """Decorator that logs calls to *func* in ``debug_stub.log``.

    Works on plain functions, staticmethods, classmethods, and methods.
    The function still executes normally (usually a no-op ``pass``).
    """
    # Unwrap staticmethod/classmethod to get the real function
    real = func
    if isinstance(real, (staticmethod, classmethod)):
        real = real.__func__

    @functools.wraps(real)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        # For bound methods, skip the 'self' arg in the log
        log_args = args
        if args and not inspect.isfunction(real) and not inspect.ismethod(real):
            # Heuristic: if first arg is 'self' (has __class__), skip it
            pass
        _log_call(getattr(real, "__qualname__", real.__name__), log_args, kwargs)
        return real(*args, **kwargs)

    return wrapper
