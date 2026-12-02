"""Ruby ``Zlib`` module — CRC32, Adler32, Deflate, and Inflate backed by Python ``zlib``."""

from __future__ import annotations

import zlib as _zlib
from typing import Any

from .metaprogramming import RubyClassMeta


def _to_bytes(data: Any) -> bytes:
    if isinstance(data, (bytes, bytearray)):
        return bytes(data)
    return str(data).encode("utf-8")


class Zlib(metaclass=RubyClassMeta):
    """Ruby ``Zlib`` module (``Zlib.crc32``, ``Zlib::Deflate``, ``Zlib::Inflate``)."""

    Error = _zlib.error
    DataError = _zlib.error
    BufError = _zlib.error

    @staticmethod
    def crc32(string: Any = b"", crc: int = 0) -> int:
        """Ruby ``Zlib.crc32([string[, crc]])`` — unsigned 32-bit CRC."""
        if string is None:
            return 0
        return _zlib.crc32(_to_bytes(string), int(crc)) & 0xFFFFFFFF

    @staticmethod
    def adler32(string: Any = b"", adler: int = 1) -> int:
        """Ruby ``Zlib.adler32([string[, adler]])`` — unsigned 32-bit Adler-32."""
        if string is None:
            return 1
        return _zlib.adler32(_to_bytes(string), int(adler)) & 0xFFFFFFFF

    class Deflate(metaclass=RubyClassMeta):
        @staticmethod
        def deflate(string: Any, level: int = -1) -> bytes:
            return _zlib.compress(_to_bytes(string), int(level))

    class Inflate(metaclass=RubyClassMeta):
        @staticmethod
        def inflate(string: Any) -> Any:
            from .string import RubyString

            raw = _zlib.decompress(_to_bytes(string))
            try:
                return RubyString(raw.decode("utf-8"))
            except UnicodeDecodeError:
                return raw
