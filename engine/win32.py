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
        # Mock the call. We lie and return 0.
        return 0

    def Call(self, *args: Any) -> int:
        """Capital-C alias for ``call`` (RGSS scripts use both)."""
        return self.call(*args)


def new(dll: str, func: str, import_sig: str, export_sig: str) -> Win32API:
    """Functional constructor matching Ruby ``Win32API.new(...)``."""
    return Win32API(dll, func, import_sig, export_sig)
