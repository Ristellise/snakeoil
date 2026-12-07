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
        if self.func in ("GetPrivateProfileInt", "GetPrivateProfileIntA") and len(args) >= 4:
            section, key, default_val, ini_path = (
                str(args[0]),
                str(args[1]),
                int(args[2]),
                str(args[3]),
            )
            raw = _read_ini_value(ini_path, section, key, None)
            if raw is None:
                return default_val
            try:
                return int(raw.strip())
            except ValueError:
                return default_val
        if self.func in ("GetPrivateProfileString", "GetPrivateProfileStringA") and len(args) >= 6:
            from collections import UserString

            section, key = str(args[0]), str(args[1])
            default_val = "" if args[2] is None else str(args[2])
            out_buf = args[3]
            max_len = int(args[4])
            ini_path = str(args[5])
            val = _read_ini_value(ini_path, section, key, default_val)
            assert val is not None
            encoded = val.encode("utf-8", "replace")[: max(0, max_len - 1)]
            if isinstance(out_buf, UserString):
                out_buf.data = encoded.decode("utf-8", "replace")
            return len(encoded)
        if self.func in ("WritePrivateProfileString", "WritePrivateProfileStringA") and len(args) >= 4:
            section, key, value, ini_path = (
                str(args[0]),
                str(args[1]),
                None if args[2] is None else str(args[2]),
                str(args[3]),
            )
            return 1 if _write_ini_value(ini_path, section, key, value) else 0
        return 0

    def Call(self, *args: Any) -> int:
        """Capital-C alias for ``call`` (RGSS scripts use both)."""
        return self.call(*args)


def new(dll: str, func: str, import_sig: str, export_sig: str) -> Win32API:
    """Functional constructor matching Ruby ``Win32API.new(...)``."""
    return Win32API(dll, func, import_sig, export_sig)


_DL_PTR_TABLE: dict[int, _DLCPtr] = {}


def _sandbox_ini_path(ini_path: str) -> str | None:
    """Return sandboxed write path ``<game_dir>/.snakeoil/<basename>`` if game dir is set."""
    import os

    from engine.rgss import archive

    gdir = archive.get_game_dir()
    if not gdir:
        return None
    norm = ini_path.replace("\\", "/").lstrip("./")
    base = os.path.basename(norm) or "Game.ini"
    return os.path.join(gdir, ".snakeoil", base)


def _read_ini_value(
    ini_path: str, section: str, key: str, default: str | None = ""
) -> str | None:
    """Read a value from a Windows-style INI file (sandboxed ``.snakeoil/`` overrides original)."""
    import configparser
    import os

    from engine.rgss import archive

    norm = ini_path.replace("\\", "/").lstrip("./")
    candidates: list[str] = []
    sb = _sandbox_ini_path(ini_path)
    if sb:
        candidates.append(sb)
    gdir = archive.get_game_dir()
    if gdir:
        candidates.append(os.path.join(gdir, norm))
    candidates.append(ini_path)

    for path in candidates:
        if os.path.isfile(path):
            cfg = configparser.ConfigParser(interpolation=None)
            try:
                with open(path, encoding="utf-8", errors="replace") as f:
                    cfg.read_file(f)
                if cfg.has_section(section) and cfg.has_option(section, key):
                    return cfg.get(section, key)
            except Exception:
                pass
    return default


def _write_ini_value(
    ini_path: str, section: str, key: str, value: str | None
) -> bool:
    """Persist an INI setting into ``<game_dir>/.snakeoil/<basename>`` without mutating game files."""
    import configparser
    import os

    target = _sandbox_ini_path(ini_path)
    if not target:
        return False
    os.makedirs(os.path.dirname(target), exist_ok=True)
    cfg = configparser.ConfigParser(interpolation=None)
    cfg.optionxform = str  # type: ignore[assignment]
    if os.path.isfile(target):
        try:
            with open(target, encoding="utf-8", errors="replace") as f:
                cfg.read_file(f)
        except Exception:
            pass
    if value is None:
        if cfg.has_section(section):
            cfg.remove_option(section, key)
    else:
        if not cfg.has_section(section):
            cfg.add_section(section)
        cfg.set(section, key, value)
    try:
        with open(target, "w", encoding="utf-8") as f:
            cfg.write(f)
        return True
    except OSError:
        return False


class _DLHandle:
    """Mock Ruby 1.9 ``DL::Handle`` returned by ``DL.dlopen``."""

    def __init__(self, name: str = "") -> None:
        self.name = str(name)

    def __getitem__(self, sym: str) -> str:
        return str(sym)

    def sym(self, name: str) -> str:
        return str(name)

    def close(self) -> int:
        return 0


class _DLCFunc:
    """Mock Ruby 1.9 ``DL::CFunc`` — emulates INI queries, returns 0 otherwise."""

    def __init__(self, addr: Any = 0, ctype: int = 0, name: str = "", *_args: Any) -> None:
        self.addr = addr
        self.ctype = ctype
        self.name = str(name) or (addr if isinstance(addr, str) else "")

    def call(self, *args: Any) -> int:
        # DL::CFunc#call receives a single Array of C arguments.
        cargs = args[0] if len(args) == 1 and isinstance(args[0], (list, tuple)) else args
        if self.name in ("GetPrivateProfileString", "GetPrivateProfileStringA") and len(cargs) >= 6:
            sec_ptr = _DL_PTR_TABLE.get(int(cargs[0]))
            key_ptr = _DL_PTR_TABLE.get(int(cargs[1]))
            def_ptr = _DL_PTR_TABLE.get(int(cargs[2])) if cargs[2] else None
            out_ptr = _DL_PTR_TABLE.get(int(cargs[3]))
            max_len = int(cargs[4])
            ini_ptr = _DL_PTR_TABLE.get(int(cargs[5]))
            if sec_ptr and key_ptr and out_ptr and ini_ptr:
                val = _read_ini_value(
                    str(ini_ptr.to_s()),
                    str(sec_ptr.to_s()),
                    str(key_ptr.to_s()),
                    str(def_ptr.to_s()) if def_ptr else "",
                )
                encoded = val.encode("utf-8", "replace")[: max(0, max_len - 1)]
                out_ptr._buf[: len(encoded)] = encoded
                if len(encoded) < len(out_ptr._buf):
                    out_ptr._buf[len(encoded)] = 0
                return len(encoded)
        return 0


class _DLCPtrMeta(type):
    def __getitem__(cls, val: Any) -> _DLCPtr:
        return _DLCPtr(val)


class _DLCPtr(metaclass=_DLCPtrMeta):
    """Mock Ruby 1.9 ``DL::CPtr`` byte buffer / pointer."""

    def __init__(self, data: Any = 0, size: int = 0) -> None:
        from collections import UserString

        if isinstance(data, (bytes, bytearray)):
            self._buf = bytearray(data)
        elif isinstance(data, (str, UserString)):
            self._buf = bytearray(str(data).encode("latin-1", "replace"))
        elif isinstance(data, int) and size > 0:
            self._buf = bytearray(size)
        else:
            self._buf = bytearray()
        _DL_PTR_TABLE[id(self)] = self

    @classmethod
    def malloc(cls, size: int) -> _DLCPtr:
        return cls(0, max(0, int(size)))

    @classmethod
    def to_ptr(cls, val: Any) -> _DLCPtr:
        return cls(val)

    def to_i(self) -> int:
        return id(self)

    def to_s(self, length: int | None = None) -> Any:
        from engine.ruby.string import RubyString

        raw = bytes(self._buf if length is None else self._buf[: max(0, int(length))])
        return RubyString(raw.decode("latin-1", "replace"))

    def __getitem__(self, key: Any) -> Any:
        from engine.ruby.string import RubyString

        if isinstance(key, tuple) and len(key) == 2:
            start, length = int(key[0]), int(key[1])
            return RubyString(bytes(self._buf[start : start + length]).decode("latin-1", "replace"))
        if isinstance(key, slice):
            return RubyString(bytes(self._buf[key]).decode("latin-1", "replace"))
        idx = int(key)
        return self._buf[idx] if 0 <= idx < len(self._buf) else 0

    def __setitem__(self, key: Any, val: Any) -> None:
        pass


class DL:
    """Mock Ruby 1.9 ``DL`` standard library module (Windows DLL FFI).

    Prevents RGSS3 Windows-only DLL memory-patching scripts from crashing on
    non-Windows hosts while letting them fall back cleanly to native RGSS APIs.
    """

    TYPE_VOID = 0
    TYPE_VOIDP = 1
    TYPE_CHAR = 2
    TYPE_SHORT = 3
    TYPE_INT = 4
    TYPE_LONG = 5
    TYPE_LONG_LONG = 6
    TYPE_FLOAT = 7
    TYPE_DOUBLE = 8
    SIZEOF_VOIDP = 8
    SIZEOF_LONG = 8
    SIZEOF_INT = 4

    Handle = _DLHandle
    CFunc = _DLCFunc
    CPtr = _DLCPtr

    @staticmethod
    def dlopen(lib: Any = "", *_args: Any) -> _DLHandle:
        return _DLHandle(str(lib))
