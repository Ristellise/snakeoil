"""Game directory discovery, ``Scripts.rvdata2`` extraction, and ``.snakeoil/`` cache prep."""

from __future__ import annotations

import os
import sys


def discover_games() -> list[str]:
    """Return all game directories found under ``tests/``."""
    found: list[str] = []
    tests_dir = "tests"
    if os.path.isdir(tests_dir):
        for name in sorted(os.listdir(tests_dir)):
            candidate = os.path.join(tests_dir, name)
            if os.path.isdir(candidate):
                for f in os.listdir(candidate):
                    if f.lower().endswith((".rgss3a", ".rgss2a", ".rgssad")) or f.lower() == "data":
                        found.append(candidate)
                        break
    return found


def resolve_game_dir(raw_path: str | None) -> str:
    """Resolve a user-supplied path (folder, archive, or Game.exe/Game.ini) to a game dir."""
    if raw_path:
        p = os.path.expanduser(raw_path.strip().strip("'\""))
        if os.path.isfile(p):
            return os.path.dirname(os.path.abspath(p))
        if os.path.isdir(p):
            return p
        print(f"[SnakeOil] Game path not found: {raw_path}", file=sys.stderr)
        sys.exit(1)
    games = discover_games()
    return games[0] if games else ""


def extract_scripts_from_bytes(raw_bytes: bytes, output_dir: str) -> int:
    """Unpack Ruby Marshal ``Scripts.rvdata2`` bytes into ``output_dir/*.rb``."""
    import io
    import zlib

    import rubymarshal.reader

    os.makedirs(output_dir, exist_ok=True)
    orig_enc = rubymarshal.reader.Reader.__dict__["_get_encoding"]
    rubymarshal.reader.Reader._get_encoding = staticmethod(lambda _attrs: "latin1")
    try:
        scripts_data = rubymarshal.reader.load(io.BytesIO(raw_bytes))
    finally:
        rubymarshal.reader.Reader._get_encoding = orig_enc

    count = 0
    for i, entry in enumerate(scripts_data):
        if not isinstance(entry, list) or len(entry) < 3:
            continue
        name, code_z = entry[1], entry[2]
        if hasattr(name, "text"):
            name = name.text
        if hasattr(code_z, "text"):
            code_z = code_z.text
        if isinstance(name, str):
            name = name.encode("latin1")
        if isinstance(code_z, str):
            code_z = code_z.encode("latin1")
        if isinstance(name, bytes):
            try:
                name = name.decode("cp932")
            except Exception:
                name = name.decode("utf-8", "ignore")
        else:
            name = str(name)
        if code_z and isinstance(code_z, bytes):
            try:
                code = zlib.decompress(code_z)
                clean = "".join(c if c.isalnum() or c in "._-" else "_" for c in name) or "Empty"
                with open(os.path.join(output_dir, f"{i:03d}_{clean}.rb"), "wb") as out:
                    out.write(code)
                count += 1
            except Exception:
                pass
    return count


def detect_unsupported_rgss(game_dir: str) -> str | None:
    """Return a human-readable engine name if *game_dir* is RPG Maker XP (RGSS1) or VX (RGSS2)."""
    if not game_dir or not os.path.isdir(game_dir):
        return None

    # 1. Inspect Game.ini (case-insensitive filename lookup).
    ini_path = None
    try:
        for entry in os.listdir(game_dir):
            if entry.lower() == "game.ini":
                ini_path = os.path.join(game_dir, entry)
                break
    except OSError:
        return None

    if ini_path and os.path.isfile(ini_path):
        try:
            with open(ini_path, encoding="utf-8", errors="replace") as f:
                text = f.read().lower()
            if "rgss3" in text or ".rvdata2" in text:
                return None
            if "rgss1" in text or ".rxdata" in text:
                return "RPG Maker XP (RGSS1)"
            if "rgss2" in text or ".rvdata" in text:
                return "RPG Maker VX (RGSS2)"
        except OSError:
            pass

    # 2. Fall back to project / archive / Data file extensions.
    try:
        top = {e.lower() for e in os.listdir(game_dir)}
    except OSError:
        return None
    if any(e.endswith((".rgss3a", ".rvproj2")) for e in top):
        return None
    if any(e.endswith((".rgssad", ".rxproj")) for e in top):
        return "RPG Maker XP (RGSS1)"
    if any(e.endswith((".rgss2a", ".rvproj")) for e in top):
        return "RPG Maker VX (RGSS2)"

    data_dir = os.path.join(game_dir, "Data")
    if os.path.isdir(data_dir):
        try:
            dfiles = {e.lower() for e in os.listdir(data_dir)}
        except OSError:
            dfiles = set()
        if "scripts.rvdata2" in dfiles:
            return None
        if "scripts.rxdata" in dfiles:
            return "RPG Maker XP (RGSS1)"
        if "scripts.rvdata" in dfiles:
            return "RPG Maker VX (RGSS2)"
    return None


def prepare_game_scripts(game_dir: str, rebuild: bool = False, explicit_game: bool = False) -> str:
    """Ensure transpiled ``.py`` scripts exist for *game_dir* and return their directory.

    For the default workspace game (when ``./game_data/*.py`` already exists and
    ``--rebuild`` is not set), uses ``./game_data``. For any newly dropped-in
    game folder, automatically extracts ``Data/Scripts.rvdata2`` from its
    archive or ``Data/`` folder into ``<game_dir>/.snakeoil/scripts`` and
    transpiles into ``<game_dir>/.snakeoil/game_data``.
    """
    from engine.transpiler.__main__ import transpile_directory

    # Default workspace fast-path
    if not explicit_game and os.path.isdir("game_data") and any(
        f.endswith(".py") for f in os.listdir("game_data")
    ):
        if rebuild and os.path.isdir("scripts"):
            n = transpile_directory("scripts", "game_data")
            print(f"[SnakeOil] Re-transpiled {n} scripts -> game_data/")
        return "game_data"

    if not game_dir:
        return "game_data"

    unsupported = detect_unsupported_rgss(game_dir)
    if unsupported is not None:
        print(
            f"[SnakeOil] Unsupported engine detected: {unsupported} ({game_dir}).\n"
            f"[SnakeOil] SnakeOil currently supports RPG Maker VX Ace (RGSS3 / .rvdata2) games only.",
            file=sys.stderr,
        )
        sys.exit(1)

    # If the user passed the default test game and ./game_data exists, use it unless --rebuild
    default_games = discover_games()
    if (
        default_games
        and os.path.abspath(game_dir) == os.path.abspath(default_games[0])
        and os.path.isdir("game_data")
        and any(f.endswith(".py") for f in os.listdir("game_data"))
        and not rebuild
    ):
        return "game_data"

    cache_root = os.path.join(game_dir, ".snakeoil")
    rb_dir = os.path.join(cache_root, "scripts")
    py_dir = os.path.join(cache_root, "game_data")

    has_cached_py = os.path.isdir(py_dir) and any(
        f.endswith(".py") for f in os.listdir(py_dir)
    )
    if has_cached_py and not rebuild:
        return py_dir

    # Read Scripts.rvdata2 / Scripts.rvdata / Scripts.rxdata from archive or loose Data/
    from engine.rgss import archive as arch_mod

    arch_mod.init(game_dir)

    raw_scripts = None
    for cand in ("Data/Scripts.rvdata2", "Data/Scripts.rvdata", "Data/Scripts.rxdata"):
        raw_scripts = arch_mod.read(cand)
        if raw_scripts is not None:
            break
        loose = arch_mod.resolve_loose(cand)
        if loose and os.path.isfile(loose):
            with open(loose, "rb") as f:
                raw_scripts = f.read()
            break

    if raw_scripts is None:
        print(
            f"[SnakeOil] Could not find Data/Scripts.rvdata2 in {game_dir}",
            file=sys.stderr,
        )
        sys.exit(1)

    n_rb = extract_scripts_from_bytes(raw_scripts, rb_dir)
    print(f"[SnakeOil] Extracted {n_rb} Ruby scripts -> {rb_dir}")
    n_py = transpile_directory(rb_dir, py_dir)
    print(f"[SnakeOil] Transpiled {n_py} Python scripts -> {py_dir}")
    return py_dir


