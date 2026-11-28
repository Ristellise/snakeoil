import os
import sys

# Ensure we can import our engine
sys.path.append(os.getcwd())

_NO_WINDOW_FLAGS = {"-h", "--help", "--list-games", "--transpile-only"}
if not (_NO_WINDOW_FLAGS & set(sys.argv[1:])):
    import engine.core as RGSS
    import engine.core as core
    import engine.ruby as ruby
    import engine.rgss as rgss
    import engine.builtin as builtin
    import engine.crash_log as crash_log
    from engine.debug_stub import reset_log as reset_stub_log
    from engine.win32 import Win32API


def load_scripts(scripts_dir: str = "game_data", load_state_path: str | None = None):
    if not os.path.exists(scripts_dir):
        print(f"Directory {scripts_dir} not found.")
        return

    # Unified shared namespace
    shared_namespace = {
        "_RGSS": core,
        "Win32API": Win32API,
        # --- Python stdlib modules used by transpiled code ---
        "re": __import__("re"),
        # --- RGSS engine classes (as globals so scripts can reopen them) ---
        "Bitmap": core.Bitmap,
        "Sprite": core.Sprite,
        "Viewport": core.Viewport,
        "Window": core.Window,
        "Plane": core.Plane,
        "Tilemap": core.Tilemap,
        "Graphics": core.Graphics,
        "Input": core.Input,
        "Font": core.Font,
        # --- Ruby stdlib (engine.ruby) ---
        "g": ruby.g,
        "Hash": ruby.Hash,
        "Array": ruby.Array,
        "RubyString": ruby.RubyString,
        "Time": ruby.Time,
        "Marshal": ruby.Marshal,
        "Math": ruby.Math,
        "GC": ruby.GC,
        "Fiber": ruby.Fiber,
        "FiberError": ruby.FiberError,
        "StandardError": ruby.StandardError,
        "RGSSError": ruby.RGSSError,
        "ArgumentError": ruby.ArgumentError,
        "RangeError": ruby.RangeError,
        "FloatDomainError": ruby.FloatDomainError,
        "NoMethodError": ruby.NoMethodError,
        "RegexpError": ruby.RegexpError,
        "SystemCallError": ruby.SystemCallError,
        "SystemStackError": ruby.SystemStackError,
        "LocalJumpError": ruby.LocalJumpError,
        "NoMemoryError": ruby.NoMemoryError,
        "ScriptError": ruby.ScriptError,
        "TypeError": ruby.TypeError,
        "RuntimeError": ruby.RuntimeError,
        "ZeroDivisionError": ruby.ZeroDivisionError,
        "NotImplementedError": ruby.NotImplementedError,
        "IndexError": ruby.IndexError,
        "IOError": ruby.IOError,
        "EOFError": ruby.EOFError,
        "NameError": ruby.NameError,
        "SyntaxError": ruby.SyntaxError,
        "SystemExit": ruby.SystemExit,
        "RE_MATCH": ruby.RE_MATCH,
        "raise_": ruby.raise_,
        "p": ruby.p,
        "puts": ruby.puts,
        "proc": ruby.proc,
        "caller": ruby.caller,
        "sprintf": ruby.sprintf,
        "loop": ruby.loop,
        "_rescue": ruby._rescue,
        "_next_block": ruby._next_block,
        "_break_block": ruby._break_block,
        "_aset": ruby._aset,
        "_ruby_truthy": ruby._ruby_truthy,
        "_cmp": ruby._cmp,
        "_ruby_div": ruby._ruby_div,
        "_to_i": ruby._to_i,
        "_to_f": ruby._to_f,
        "_to_s": ruby._to_s,
        "_next": ruby._next,
        "_ceil": ruby._ceil,
        "_floor": ruby._floor,
        "_round": ruby._round,
        "_truncate": ruby._truncate,
        "_even": ruby._even,
        "_odd": ruby._odd,
        "_pred": ruby._pred,
        "_chr": ruby._chr,
        "_gcd": ruby._gcd,
        "_digits": ruby._digits,
        "_divmod": ruby._divmod,
        "_pow": ruby._pow,
        "_finite": ruby._finite,
        "_nan": ruby._nan,
        "_step": ruby._step,
        "_to_a": ruby._to_a,
        "_const_get": ruby._const_get,
        "eval": ruby.ruby_eval,
        "_defined": ruby._defined,
        "_re_compile": ruby._re_compile,
        "_augassign_attr": ruby._augassign_attr,
        "_register_scoped": ruby._register_scoped,
        "_self_ref": ruby._self_ref,
        "rand": ruby.rand,
        "srand": ruby.srand,
        "_instance_methods": ruby._instance_methods,
        "attr_reader": ruby.attr_reader,
        "attr_writer": ruby.attr_writer,
        "attr_accessor": ruby.attr_accessor,
        "attr": ruby.attr,
        "include": ruby.include,
        "extend": ruby.extend,
        "module_function": ruby.module_function,
        "alias_method": ruby.alias_method,
        "remove_method": ruby.remove_method,
        "undef_method": ruby.undef_method,
        "private": ruby.private,
        "protected": ruby.protected,
        "public": ruby.public,
        "_classmethod": ruby._classmethod,
        "_reopen_class": ruby._reopen_class,
        "Enumerable": ruby.Enumerable,
        "Comparable": ruby.Comparable,
        "Kernel": ruby.Kernel,
        "Singleton": ruby.Singleton,
        "RubyObject": ruby.RubyObject,
        # --- Ruby built-in class names (for is_a?/kind_of?/instance_of? checks) ---
        "String": ruby.String,
        "Integer": ruby.Integer,
        "Float": ruby.Float,
        "Numeric": ruby.Numeric,
        "Object": ruby.Object,
        "NilClass": ruby.NilClass,
        "TrueClass": ruby.TrueClass,
        "FalseClass": ruby.FalseClass,
        "Symbol": ruby.Symbol,
        "Proc": ruby.Proc,
        "Range": ruby.Range,
        "Regexp": ruby.Regexp,
        "Struct": ruby.Struct,
        "instance_eval": ruby.instance_eval,
        "class_eval": ruby.class_eval,
        "module_eval": ruby.module_eval,
        "define_method": ruby.define_method,
        # --- RGSS engine (engine.rgss) ---
        "load_data": rgss.load_data,
        "save_data": rgss.save_data,
        "msgbox": rgss.msgbox,
        "msgbox_p": rgss.msgbox_p,
        "rgss_main": rgss.rgss_main,
        "rgss_stop": rgss.rgss_stop,
        "Sound": rgss.Sound,
        "Audio": rgss.Audio,
        "Thread": rgss.Thread,
        "File": rgss.File,
        "FileTest": rgss.FileTest,
        "Dir": rgss.Dir,
        "RPG": rgss.RPG,
        # --- Core iterators & block control ---
        "each": core.each,
        "times": core.times,
        "upto": core.upto,
        "downto": core.downto,
        "BreakFromBlock": core.BreakFromBlock,
        "NextFromBlock": core.NextFromBlock,
        "ReturnFromBlock": core.ReturnFromBlock,
        # --- Builtins (Rect, Color, Tone, Table) ---
        **builtin.__dict__,
    }

    # Inject RPG data-class flat names (RPG__BaseItem, RPG__Weapon, ...) so
    # scripts that reopen ``RPG::Foo < RPG::Bar`` resolve the correct
    # superclass via ``globals().get('RPG__Bar', ...)``.
    from engine.rgss import rpg as _rpg_data
    shared_namespace.update(_rpg_data.FLAT_NAMES)

    # Sort files to ensure predictable execution order
    files = sorted([f for f in os.listdir(scripts_dir) if f.endswith(".py")])

    error_count = 0
    for filename in files:
        if load_state_path and filename.endswith("_Main.py"):
            continue
        filepath = os.path.join(scripts_dir, filename)
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                code = f.read()
                compiled = compile(code, filepath, "exec")
                exec(compiled, shared_namespace)
        except Exception as e:
            error_count += 1
            crash_log.log_exception(f"load {filename}", e)
            print(f"Failed to execute {filename}: {e}")

    if error_count > 0:
        print(f"CRITICAL: {error_count} scripts failed to load. Exiting.")
        sys.exit(1)

    if load_state_path:
        from engine.rgss.functions import load_crash_state

        def _boot_saved_state() -> None:
            sm = shared_namespace["SceneManager"]
            dm = shared_namespace["DataManager"]
            dm.init()
            load_crash_state(load_state_path, shared_namespace)
            sm.goto(shared_namespace["Scene_Map"])
            while sm.scene() is not None:
                sm.scene().main()

        rgss.rgss_main(_boot_saved_state)


def _discover_games() -> list[str]:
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


def _resolve_game_dir(raw_path: str | None) -> str:
    """Resolve a user-supplied path (folder, archive, or Game.exe/Game.ini) to a game dir."""
    if raw_path:
        p = os.path.expanduser(raw_path.strip().strip("'\""))
        if os.path.isfile(p):
            return os.path.dirname(os.path.abspath(p))
        if os.path.isdir(p):
            return p
        print(f"[SnakeOil] Game path not found: {raw_path}", file=sys.stderr)
        sys.exit(1)
    games = _discover_games()
    return games[0] if games else ""


def _extract_scripts_from_bytes(raw_bytes: bytes, output_dir: str) -> int:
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


def _prepare_game_scripts(game_dir: str, rebuild: bool = False, explicit_game: bool = False) -> str:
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

    # If the user passed the default test game and ./game_data exists, use it unless --rebuild
    default_games = _discover_games()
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
    import importlib.util

    spec = importlib.util.spec_from_file_location(" _arch", "engine/rgss/archive.py")
    arch_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(arch_mod)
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

    n_rb = _extract_scripts_from_bytes(raw_scripts, rb_dir)
    print(f"[SnakeOil] Extracted {n_rb} Ruby scripts -> {rb_dir}")
    n_py = transpile_directory(rb_dir, py_dir)
    print(f"[SnakeOil] Transpiled {n_py} Python scripts -> {py_dir}")
    return py_dir


def _build_parser():
    import argparse

    p = argparse.ArgumentParser(
        prog="snakeoil",
        description="SnakeOil — Cross-platform RPG Maker (RGSS3 -> Python) runtime.",
        epilog=(
            "Examples:\n"
            '  .venv/bin/python main.py "/path/to/My Game"        # drag & drop folder or Game.rgss3a\n'
            '  .venv/bin/python main.py "/path/to/My Game" --rebuild\n'
            "  .venv/bin/python main.py --tas                     # run with tas.txt\n"
            "  .venv/bin/python main.py --load-state crash_state.bin\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument(
        "game_path",
        nargs="?",
        default=None,
        help="Path to game folder, .rgss3a archive, or Game.exe (drag-and-drop supported)",
    )
    p.add_argument(
        "-g",
        "--game",
        dest="game_flag",
        default=None,
        help="Path to game folder (alternative to positional game_path)",
    )
    p.add_argument(
        "--rebuild",
        "--retranspile",
        action="store_true",
        help="Force re-extracting and re-transpiling the game's Ruby scripts",
    )
    p.add_argument(
        "--transpile-only",
        action="store_true",
        help="Extract and transpile the game's scripts without launching the window",
    )
    p.add_argument(
        "--list-games",
        action="store_true",
        help="List auto-discovered games in tests/ and exit",
    )
    p.add_argument(
        "--tas",
        nargs="?",
        const="tas.txt",
        default=None,
        metavar="SCRIPT",
        help="Enable automated TAS input playback (default: tas.txt)",
    )
    p.add_argument(
        "--load-state",
        dest="load_state",
        default=None,
        metavar="FILE",
        help="Boot directly into Scene_Map from a saved crash_state.bin snapshot",
    )
    return p


def main():
    parser = _build_parser()
    args = parser.parse_args()

    if args.list_games:
        games = _discover_games()
        if not games:
            print("No games found in tests/.")
        else:
            print("Discovered games:")
            for gpath in games:
                print(f"  - {gpath}")
        return

    raw_game = args.game_flag or args.game_path
    game_dir = _resolve_game_dir(raw_game)
    scripts_dir = _prepare_game_scripts(
        game_dir, rebuild=args.rebuild, explicit_game=bool(raw_game)
    )

    if args.transpile_only:
        print(f"[SnakeOil] Scripts ready at: {scripts_dir}")
        return

    print("SnakeOil Engine Starting...")
    crash_log.start_log()
    reset_stub_log()

    if game_dir:
        from engine.rgss import archive
        archive.init(game_dir)

    if args.tas is not None:
        from engine.tas import TASPlayer
        from engine.core.input import set_tas

        set_tas(TASPlayer(args.tas))
        print(f"WINPID {os.getpid()}", flush=True)

    # Initialize the audio engine (SDL_mixer).
    from engine.core import audio
    audio.init()

    # Load all transpiled scripts and run the game loop.
    load_scripts(scripts_dir=scripts_dir, load_state_path=args.load_state)
    from engine.core import audio
    audio.init()

    # Load all transpiled scripts. The last script (381_Main.py) calls
    # ``rgss_main(SceneManager.run)``, which runs the entire game loop.
    # ``rgss_main`` exits the process on crash or normal completion, so
    # there is no separate game loop here.
    load_scripts()


if __name__ == "__main__":
    main()
