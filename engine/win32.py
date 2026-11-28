"""Win32API mock — the "Liar" module.

RGSS scripts use ``Win32API.new(dll, func, import_sig, export_sig).call(...)``
to invoke native Windows DLLs. We mock every call to return 0 so scripts
never touch real ctypes. This is core to the Crash-Free Execution philosophy."""

from __future__ import annotations

from typing import Any


class Win32API:
    """A mock Win32API object. ``call``/``Call`` always return 0."""

    dll: str
    func: str

    def __init__(self, dll: str, func: str, import_sig: str, export_sig: str) -> None:
        self.dll = dll
        self.func = func

    def call(self, *args: Any) -> int:
        # Provide a valid 1920x1080 desktop work area for SystemParametersInfo(SPI_GETWORKAREA)
        # so fullscreen scripts (e.g. Cacao WND_SIZE v1.0) that don't nil-check GetDesktopRect
        # receive a valid Rect(0, 0, 1920, 1080).
        if self.func == "SystemParametersInfo" and len(args) >= 3:
            import struct
            from collections import UserString

            buf = args[2]
            if isinstance(buf, UserString):
                buf.data = struct.pack("<4i", 0, 0, 1920, 1080).decode("latin-1")
                return 1
        return 0

    def Call(self, *args: Any) -> int:
        """Capital-C alias for ``call`` (RGSS scripts use both)."""
        return self.call(*args)


def new(dll: str, func: str, import_sig: str, export_sig: str) -> Win32API:
    """Functional constructor matching Ruby ``Win32API.new(...)``."""
    return Win32API(dll, func, import_sig, export_sig)
