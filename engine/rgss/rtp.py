"""RPG Maker VX Ace RTP (Runtime Package) auto-downloader and pure-Python unpacker.

Many RPG Maker VX Ace games omit standard Enterbrain assets (`Dungeon_A1.png`,
`Cursor2.ogg`, `VL-Gothic-Regular.ttf`, etc.) from their `.rgss3a` archive and
set `RTP=RPGVXAce` in `Game.ini`.

On first launch of an RTP-dependent game, this module automatically downloads
`https://assets.rpgmakerweb.com/RPGVXAce_RTP.zip` and extracts the Inno Setup
5.4.2 payload (`RTP100/Setup.exe` + `RTP100/Setup-1.bin`) in 100% pure Python
(`urllib` + `zipfile` + `lzma` + `zlib` + `hashlib`) into the user cache dir
(`~/.cache/snakeoil/rtp/RPGVXAce` on Linux/macOS, `%LOCALAPPDATA%\\SnakeOil\\rtp`
on Windows) so no Wine or external extractor is ever required.
"""

from __future__ import annotations

import hashlib
import lzma
import os
import struct
import sys
import tempfile
import urllib.request
import zipfile
import zlib

RTP_VXACE_URL = "https://assets.rpgmakerweb.com/RPGVXAce_RTP.zip"
_SENTINEL_REL = os.path.join("Graphics", "System", "Window.png")
_PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)


def get_rtp_dir(rtp_name: str = "RPGVXAce") -> str:
    """Return the portable project-local RTP cache directory (``<project>/.rtp/<rtp_name>``)."""
    env_override = os.environ.get("SNAKEOIL_RTP_DIR")
    if env_override:
        return env_override
    return os.path.join(_PROJECT_ROOT, ".rtp", rtp_name)


def is_rtp_installed(rtp_name: str = "RPGVXAce") -> bool:
    """Return True if *rtp_name* is already extracted on disk."""
    return os.path.isfile(os.path.join(get_rtp_dir(rtp_name), _SENTINEL_REL))


def read_game_ini_rtp(game_dir: str) -> str:
    """Read the ``RTP=...`` value from ``<game_dir>/Game.ini`` (or ``""``)."""
    if not game_dir or not os.path.isdir(game_dir):
        return ""
    ini_path = None
    for entry in os.listdir(game_dir):
        if entry.lower() == "game.ini":
            ini_path = os.path.join(game_dir, entry)
            break
    if not ini_path or not os.path.isfile(ini_path):
        return ""
    try:
        with open(ini_path, "rb") as f:
            raw = f.read()
        for line in raw.decode("cp932", errors="ignore").splitlines():
            s = line.strip()
            if s.upper().startswith("RTP") and "=" in s:
                key, val = s.split("=", 1)
                if key.strip().upper().startswith("RTP"):
                    v = val.strip()
                    if v:
                        return v
    except OSError:
        pass
    return ""


def _read_inno_header_stream(buf: bytes, pos: int) -> tuple[bytes, int]:
    """Read and decompress one Inno Setup ``TCompressedBlockReader`` header stream."""
    _hdr_crc, stored_size, compressed = struct.unpack_from("<IIB", buf, pos)
    pos += 9
    end = pos + stored_size
    raw_blocks = bytearray()
    while pos < end:
        blk_crc = struct.unpack_from("<I", buf, pos)[0]
        pos += 4
        chunk_len = min(4096, end - pos)
        chunk = buf[pos : pos + chunk_len]
        if (zlib.crc32(chunk) & 0xFFFFFFFF) != blk_crc:
            raise ValueError("Inno Setup header block CRC mismatch")
        raw_blocks.extend(chunk)
        pos += chunk_len

    if compressed:
        props = raw_blocks[0]
        dict_size = struct.unpack_from("<I", raw_blocks, 1)[0]
        pb, rem = divmod(props, 45)
        lp, lc = divmod(rem, 9)
        dec = lzma.LZMADecompressor(
            format=lzma.FORMAT_RAW,
            filters=[
                {
                    "id": lzma.FILTER_LZMA1,
                    "lc": lc,
                    "lp": lp,
                    "pb": pb,
                    "dict_size": dict_size,
                }
            ],
        )
        return dec.decompress(bytes(raw_blocks[5:])), pos
    return bytes(raw_blocks), pos


def _parse_inno_manifest(exe_bytes: bytes) -> list[tuple[str, int, int, bytes]]:
    """Parse ``Setup.exe`` (Inno Setup 5.4.2 Unicode) into ``(rel_path, sub_offset, size, sha1)``."""
    sig = b"Inno Setup Setup Data (5.4.2) (u)"
    sig_idx = exe_bytes.rfind(sig)
    rdlpt = exe_bytes.find(b"rDlPt")
    if rdlpt != -1:
        setup0_off = struct.unpack_from("<I", exe_bytes, rdlpt + 32)[0]
        if exe_bytes[setup0_off : setup0_off + len(sig)] == sig:
            sig_idx = setup0_off
    if sig_idx == -1:
        raise ValueError("Unsupported Setup.exe version (expected Inno Setup 5.4.2 Unicode)")

    stream0, next_pos = _read_inno_header_stream(exe_bytes, sig_idx + 64)
    stream1, _ = _read_inno_header_stream(exe_bytes, next_pos)

    loc_size = 74
    if len(stream1) % loc_size != 0:
        raise ValueError(f"Unexpected Inno location stream size: {len(stream1)}")
    num_locs = len(stream1) // loc_size

    locations: list[tuple[int, int, bytes]] = []
    for i in range(num_locs):
        base = i * loc_size
        _fs, _ls, _start_off, sub_off, orig_sz, _comp_sz = struct.unpack_from(
            "<IIIQQQ", stream1, base
        )
        sha1 = stream1[base + 36 : base + 56]
        locations.append((sub_off, orig_sz, sha1))

    # Extract all "{app}\..." UTF-16LE length-prefixed destination strings from stream0.
    pat = "{app}\\".encode("utf-16le")
    found_paths: list[tuple[str, int]] = []
    pos = 0
    while True:
        idx = stream0.find(pat, pos)
        if idx == -1:
            break
        byte_len = struct.unpack_from("<I", stream0, idx - 4)[0]
        raw_str = stream0[idx : idx + byte_len].decode("utf-16le", errors="replace")
        end_pos = idx + byte_len
        found_paths.append((raw_str, end_pos))
        pos = end_pos

    # Skip UninstallDisplayIcon (the first "{app}\Game.ico" in SetupHeader) when
    # there are num_locs + 1 matches, and verify each TSetupFileEntry's LocationEntry.
    if len(found_paths) == num_locs + 1:
        found_paths = found_paths[1:]

    manifest: list[tuple[str, int, int, bytes]] = []
    for raw_str, end_pos in found_paths:
        loc_idx = struct.unpack_from("<i", stream0, end_pos + 52)[0]
        if 0 <= loc_idx < num_locs:
            rel = raw_str[len("{app}\\") :].replace("\\", "/")
            sub_off, orig_sz, sha1 = locations[loc_idx]
            manifest.append((rel, sub_off, orig_sz, sha1))

    manifest.sort(key=lambda item: item[1])
    return manifest


def _download_with_progress(url: str, dest_path: str) -> None:
    """Download *url* to *dest_path* with a terminal progress indicator."""
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 SnakeOil/0.1"})
    with urllib.request.urlopen(req, timeout=60) as resp, open(dest_path, "wb") as out:
        total = int(resp.headers.get("Content-Length") or 0)
        downloaded = 0
        last_pct = -1
        while True:
            chunk = resp.read(256 * 1024)
            if not chunk:
                break
            out.write(chunk)
            downloaded += len(chunk)
            if total > 0:
                pct = int(downloaded * 100 / total)
                if pct != last_pct:
                    last_pct = pct
                    mb_done = downloaded / (1024 * 1024)
                    mb_tot = total / (1024 * 1024)
                    print(
                        f"\r[RTP] Downloading RPGVXAce_RTP.zip: {mb_done:5.1f} / {mb_tot:5.1f} MB ({pct:3d}%)",
                        end="",
                        flush=True,
                    )
        print(flush=True)


def _extract_rtp_zip(zip_path: str, target_dir: str) -> int:
    """Extract all RTP files from ``RPGVXAce_RTP.zip`` into *target_dir*."""
    with zipfile.ZipFile(zip_path, "r") as zf:
        exe_name = next((n for n in zf.namelist() if n.lower().endswith("setup.exe")), None)
        bin_name = next((n for n in zf.namelist() if n.lower().endswith("setup-1.bin")), None)
        if not exe_name or not bin_name:
            raise ValueError("RPGVXAce_RTP.zip missing Setup.exe or Setup-1.bin")

        exe_bytes = zf.read(exe_name)
        manifest = _parse_inno_manifest(exe_bytes)

        with zf.open(bin_name, "r") as bin_stream:
            header = bin_stream.read(21)
            if header[:8] != b"idska32\x1a" or header[12:16] != b"zlb\x1a":
                raise ValueError("Unexpected Setup-1.bin slice header")
            props = header[16]
            dict_size = struct.unpack_from("<I", header, 17)[0]
            pb, rem = divmod(props, 45)
            lp, lc = divmod(rem, 9)
            dec = lzma.LZMADecompressor(
                format=lzma.FORMAT_RAW,
                filters=[
                    {
                        "id": lzma.FILTER_LZMA1,
                        "lc": lc,
                        "lp": lp,
                        "pb": pb,
                        "dict_size": dict_size,
                    }
                ],
            )

            buf = bytearray()
            stream_offset = 0  # decompressed byte offset corresponding to buf[0]

            def _ensure_bytes(needed_end: int) -> None:
                while stream_offset + len(buf) < needed_end:
                    if dec.needs_input:
                        comp = bin_stream.read(256 * 1024)
                        if not comp:
                            raise EOFError("Unexpected EOF in Setup-1.bin LZMA stream")
                        chunk = dec.decompress(comp, max_length=1024 * 1024)
                    else:
                        chunk = dec.decompress(b"", max_length=1024 * 1024)
                    if chunk:
                        buf.extend(chunk)

            total_files = len(manifest)
            for idx, (rel_path, sub_off, orig_sz, expected_sha1) in enumerate(manifest, 1):
                _ensure_bytes(sub_off + orig_sz)
                rel_start = sub_off - stream_offset
                file_bytes = bytes(buf[rel_start : rel_start + orig_sz])
                del buf[: rel_start + orig_sz]
                stream_offset = sub_off + orig_sz

                actual_sha1 = hashlib.sha1(file_bytes).digest()
                if actual_sha1 != expected_sha1:
                    raise ValueError(f"SHA-1 mismatch extracting {rel_path}")

                out_path = os.path.join(target_dir, *rel_path.split("/"))
                os.makedirs(os.path.dirname(out_path), exist_ok=True)
                with open(out_path, "wb") as out_f:
                    out_f.write(file_bytes)

                if idx % 50 == 0 or idx == total_files:
                    print(
                        f"\r[RTP] Extracting RPGVXAce RTP: {idx}/{total_files} files...",
                        end="",
                        flush=True,
                    )
            print(flush=True)
    return len(manifest)


def ensure_rtp(game_dir: str = "", force_download: bool = False) -> str | None:
    """Ensure the RPGVXAce RTP is available if *game_dir* requires it (or *force_download*).

    Returns the RTP directory path if installed/downloaded, or ``None``.
    """
    rtp_dir = get_rtp_dir("RPGVXAce")
    if is_rtp_installed("RPGVXAce") and not force_download:
        return rtp_dir

    needed_rtp = read_game_ini_rtp(game_dir)
    if not force_download and needed_rtp.lower() != "rpgvxace":
        return None

    print(f"[RTP] Game requires RPGVXAce RTP -> caching to {rtp_dir}")
    os.makedirs(rtp_dir, exist_ok=True)
    fd, tmp_zip = tempfile.mkstemp(prefix="RPGVXAce_RTP_", suffix=".zip", dir=rtp_dir)
    os.close(fd)
    try:
        _download_with_progress(RTP_VXACE_URL, tmp_zip)
        count = _extract_rtp_zip(tmp_zip, rtp_dir)
        print(f"[RTP] Installed {count} RTP assets -> {rtp_dir}")
    finally:
        if os.path.exists(tmp_zip):
            try:
                os.remove(tmp_zip)
            except OSError:
                pass
    return rtp_dir if is_rtp_installed("RPGVXAce") else None
