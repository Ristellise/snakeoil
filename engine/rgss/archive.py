"""RGSS3A archive reader — decrypt and serve files directly from ``.rgss3a``.

Replaces the unpack-to-disk workflow. The engine opens the archive once,
builds a name→entry index, and decrypts individual entries on demand.


    from engine.rgss import archive
    archive.init("tests/Game-Kiss me in the fallen paradise")
    data = archive.read("Data/Actors.rvdata2")   # → bytes or None
"""

from __future__ import annotations

import os
import struct
from io import BytesIO
from typing import Any

# ---------------------------------------------------------------------------
# Crypto primitives
# ---------------------------------------------------------------------------

_MAGIC_MUL = 7
_MAGIC_ADD = 3
_MASK = 0xFFFFFFFF


def _advance(magic: int) -> tuple[int, int]:
    """Advance the XOR key. Returns ``(old_magic, new_magic)``."""
    old = magic
    magic = (magic * _MAGIC_MUL + _MAGIC_ADD) & _MASK
    return old, magic


def _ru32(stream: Any) -> int | None:
    data = stream.read(4)
    if len(data) < 4:
        return None
    return struct.unpack("<I", data)[0]


# ---------------------------------------------------------------------------
# Entry / Archive
# ---------------------------------------------------------------------------

class _Entry:
    __slots__ = ("name", "offset", "size", "magic")

    def __init__(self, name: str, offset: int, size: int, magic: int):
        self.name = name
        self.offset = offset
        self.size = size
        self.magic = magic


class RGSSArchive:
    """Read-only reader for RGSS encrypted archives (v1/v2/v3)."""

    def __init__(self, path: str):
        self._stream = open(path, "rb")
        self._entries: dict[str, _Entry] = {}
        self._entries_lower: dict[str, _Entry] = {}
        self._read_index()
        for k, v in self._entries.items():
            self._entries_lower[k.lower()] = v

    # -- index parsing --------------------------------------------------

    def _read_index(self) -> None:
        stream = self._stream
        header = stream.read(8)
        if header[:6] != b"RGSSAD":
            self._stream.close()
            raise ValueError("Not an RGSS archive")
        version = header[7]
        if version == 3:
            self._read_rgss3a()
        elif version in (1, 2):
            self._read_rgssad(version)
        else:
            self._stream.close()
            raise ValueError(f"Unsupported RGSS archive version {version}")

    def _read_rgss3a(self) -> None:
        stream = self._stream
        stream.seek(8)
        magic = _ru32(stream)
        if magic is None:
            raise ValueError("Magic number read failed")
        magic = (magic * 9 + 3) & _MASK

        while True:
            offset = _ru32(stream)
            if offset is None:
                break
            offset ^= magic
            if offset == 0:
                break
            size = _ru32(stream) ^ magic
            start_magic = _ru32(stream) ^ magic
            name_len = _ru32(stream) ^ magic

            name = bytearray()
            for i in range(name_len):
                b = stream.read(1)[0]
                b ^= (magic >> ((i % 4) * 8)) & 0xFF
                name.append(b)
            name = name.replace(b"\\", b"/").decode("utf-8", "ignore")
            self._entries[name] = _Entry(name, offset, size, start_magic)

    def _read_rgssad(self, version: int) -> None:
        stream = self._stream
        magic = 0xDEADCAFE
        stream.seek(8)

        while True:
            name_len = _ru32(stream)
            if name_len is None:
                break
            name_len ^= _advance(magic)[0]

            name = bytearray()
            for _ in range(name_len):
                b = stream.read(1)[0]
                b ^= _advance(magic)[0] & 0xFF
                name.append(b)
            name = name.replace(b"\\", b"/").decode("utf-8", "ignore")

            size = _ru32(stream)
            if size is None:
                break
            size ^= _advance(magic)[0]
            offset = stream.tell()
            stream.seek(size, 1)
            self._entries[name] = _Entry(name, offset, size, magic)

    # -- public API -----------------------------------------------------

    def contains(self, name: str) -> bool:
        norm = name.replace("\\", "/")
        return norm in self._entries or norm.lower() in self._entries_lower

    def read(self, name: str) -> bytes | None:
        norm = name.replace("\\", "/")
        entry = self._entries.get(norm) or self._entries_lower.get(norm.lower())
        if entry is None:
            return None
        return self._decrypt(entry)

    def _decrypt(self, entry: _Entry) -> bytes:
        stream = self._stream
        stream.seek(entry.offset)
        magic = entry.magic
        remaining = entry.size
        out = bytearray()

        while remaining > 0:
            chunk_size = min(8192, remaining)
            chunk = bytearray(stream.read(chunk_size))
            if not chunk:
                break

            aligned = (len(chunk) // 4) * 4
            for i in range(0, aligned, 4):
                old_magic, magic = _advance(magic)
                val = struct.unpack_from("<I", chunk, i)[0]
                val ^= old_magic
                struct.pack_into("<I", chunk, i, val)

            for i in range(aligned, len(chunk)):
                chunk[i] ^= (magic >> ((i % 4) * 8)) & 0xFF

            out.extend(chunk)
            remaining -= len(chunk)

        return bytes(out)

    def close(self) -> None:
        if self._stream and not self._stream.closed:
            self._stream.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


# ---------------------------------------------------------------------------
# Module-level singleton
# ---------------------------------------------------------------------------

_archive: RGSSArchive | None = None
_game_dir: str = ""
_rtp_dir: str = ""


def init(game_dir: str) -> None:
    """Discover and open the ``.rgss3a`` in *game_dir* (and attach RTP if needed).

    If no archive is found, the engine falls back to loose files only.
    """
    global _archive, _game_dir, _rtp_dir
    _archive = None
    _game_dir = game_dir

    from .rtp import ensure_rtp

    rtp = ensure_rtp(game_dir)
    if rtp:
        _rtp_dir = rtp

    for fname in os.listdir(game_dir):
        if fname.lower().endswith(".rgss3a"):
            path = os.path.join(game_dir, fname)
            _archive = RGSSArchive(path)
            print(f"[archive] opened {path} ({len(_archive._entries)} entries)")
            return

    print(f"[archive] no .rgss3a in {game_dir} — loose files only")


def get_game_dir() -> str:
    return _game_dir


def get_rtp_dir() -> str:
    return _rtp_dir


def read(name: str) -> bytes | None:
    """Read a file from the archive by its internal path (e.g. ``Data/Actors.rvdata2``)."""
    if _archive is None:
        return None
    return _archive.read(name)


def contains(name: str) -> bool:
    if _archive is None:
        return False
    return _archive.contains(name)


def _walk_case_insensitive(root_dir: str, norm_rel: str) -> str | None:
    """Resolve *norm_rel* inside *root_dir* case-insensitively."""
    if not root_dir:
        return None
    candidate = os.path.join(root_dir, norm_rel)
    if os.path.isfile(candidate):
        return candidate
    curr = root_dir
    for part in norm_rel.split("/"):
        if not os.path.isdir(curr):
            return None
        exact = os.path.join(curr, part)
        if os.path.exists(exact):
            curr = exact
            continue
        plow = part.lower()
        matched = None
        try:
            for entry in os.listdir(curr):
                if entry.lower() == plow:
                    matched = os.path.join(curr, entry)
                    break
        except OSError:
            return None
        if matched is None:
            return None
        curr = matched
    return curr if os.path.isfile(curr) else None


def resolve_loose(name: str) -> str | None:
    """Find a loose file in the game directory or RTP directory (case-insensitive)."""
    norm = name.replace("\\", "/").lstrip("/")
    for root in (_game_dir, _rtp_dir):
        if root:
            found = _walk_case_insensitive(root, norm)
            if found is not None:
                return found
    return None


def open_loose(name: str) -> Any | None:
    """Open a loose file from the game directory. Returns a file object or ``None``."""
    path = resolve_loose(name)
    if path is not None:
        return open(path, "rb")
    return None


_logged_missing: set[tuple[str, str]] = set()


def log_missing_asset(kind: str, path: str) -> None:
    """Log a missed asset load once per unique ``(kind, path)`` to stderr and ``debug_stub.log``."""
    import sys
    import time

    norm = str(path).replace("\\", "/")
    if not norm:
        return
    key = (kind, norm)
    if key in _logged_missing:
        return
    _logged_missing.add(key)
    msg = f"[Asset] Missing {kind}: {norm}"
    print(msg, file=sys.stderr, flush=True)
    try:
        from engine.debug_stub import _LOG_PATH

        if _LOG_PATH.exists():
            ts = time.strftime("%H:%M:%S")
            with _LOG_PATH.open("a", encoding="utf-8") as f:
                f.write(f"[{ts}] {msg}\n")
    except Exception:
        pass
