import os
import sys

# Ensure we can import our engine
sys.path.append(os.getcwd())


def load_scripts(
    scripts_dir: str = "game_data",
    load_state_path: str | None = None,
    render_map_spec: tuple[int, str] | None = None,
    teleport_spec: tuple[int, int, int, int] | None = None,
):
    import engine.core as core
    import engine.ruby as ruby
    import engine.rgss as rgss
    import engine.builtin as builtin
    import engine.crash_log as crash_log
    from engine.win32 import Win32API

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
        "Zlib": ruby.Zlib,
        "Fiber": ruby.Fiber,
        "FiberError": ruby.FiberError,
        "StandardError": ruby.StandardError,
        "RGSSError": ruby.RGSSError,
        "RGSSReset": ruby.RGSSReset,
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
        "Errno": ruby.Errno,
        "TOPLEVEL_BINDING": ruby.TOPLEVEL_BINDING,
        "Class": type,
        "Module": type,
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
        "_aget": ruby._aget,
        "_aset": ruby._aset,
        "_ruby_slice": ruby._ruby_slice,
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
        "private_class_method": ruby.private_class_method,
        "public_class_method": ruby.public_class_method,
        "protected": ruby.protected,
        "public": ruby.public,
        "_classmethod": ruby._classmethod,
        "_DeferredSelfNew": ruby._DeferredSelfNew,
        "_reopen_class": ruby._reopen_class,
        "RUBY_PLATFORM": ruby.RUBY_PLATFORM,
        "RUBY_VERSION": ruby.RUBY_VERSION,
        "RUBY_ENGINE": ruby.RUBY_ENGINE,
        "RUBY_RELEASE_DATE": ruby.RUBY_RELEASE_DATE,
        "RUBY_PATCHLEVEL": ruby.RUBY_PATCHLEVEL,
        "Enumerable": ruby.Enumerable,
        "Comparable": ruby.Comparable,
        "Kernel": ruby.Kernel,
        "Singleton": ruby.Singleton,
        "BasicObject": ruby.RubyObject,
        "Object": ruby.RubyObject,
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
    from engine.core import _state as _core_state

    _core_state._shared_ns = shared_namespace

    # Sort files to ensure predictable execution order
    files = sorted([f for f in os.listdir(scripts_dir) if f.endswith(".py")])

    skip_main = bool(load_state_path or render_map_spec or teleport_spec)
    error_count = 0
    for filename in files:
        if skip_main and filename.endswith("_Main.py"):
            continue
        filepath = os.path.join(scripts_dir, filename)
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                code = f.read()
                compiled = compile(code, filepath, "exec")
                shared_namespace["__FILE__"] = ruby.RubyString(filename)
                exec(compiled, shared_namespace)
        except Exception as e:
            error_count += 1
            crash_log.log_exception(f"load {filename}", e)
            print(f"Failed to execute {filename}: {e}")

    if error_count > 0:
        print(f"CRITICAL: {error_count} scripts failed to load. Exiting.")
        sys.exit(1)

    if render_map_spec is not None:
        map_target, out_dest = render_map_spec
        dm = shared_namespace["DataManager"]
        dm.init()
        dm.setup_new_game()

        if map_target == "all":
            os.makedirs(out_dest, exist_ok=True)
            map_infos = ruby.g.data_mapinfos
            map_ids = sorted(int(k) for k in map_infos.keys())
            total = len(map_ids)
            ok_count = 0
            failures: list[tuple[int, str]] = []
            ruby.g.game_player._transparent = True
            for idx, mid in enumerate(map_ids, 1):
                info = map_infos[mid]
                raw_name = str(info.name()) if info is not None else ""
                safe_name = "".join(
                    c if c.isalnum() or c in "._-" else "_" for c in raw_name
                ).strip("_") or "Map"
                out_png = os.path.join(out_dest, f"{mid:03d}_{safe_name}.png")
                try:
                    ruby.g.game_map.setup(mid)
                    mw = int(ruby.g.game_map.width()) * 32
                    mh = int(ruby.g.game_map.height()) * 32
                    ruby.g.game_map._display_x = 0.0
                    ruby.g.game_map._display_y = 0.0
                    spriteset = shared_namespace["Spriteset_Map"]()
                    spriteset.update()
                    core.Graphics.render_offscreen_png(mw, mh, out_png, quiet=True)
                    spriteset.dispose()
                    ok_count += 1
                except Exception as exc:
                    failures.append((mid, str(exc)))
                finally:
                    for el in list(core._state._elements):
                        try:
                            el.dispose()
                        except Exception:
                            pass
                    core._state._elements.clear()
                if idx % 25 == 0 or idx == total:
                    print(
                        f"\r[RenderMap] Rendered {idx}/{total} maps -> {out_dest}",
                        end="",
                        flush=True,
                    )
            print(flush=True)
            print(
                f"[RenderMap] Done: {ok_count}/{total} maps saved to {out_dest}"
                + (f" ({len(failures)} failed)" if failures else "")
            )
            for f_mid, f_err in failures[:20]:
                print(f"  [!] Map {f_mid:03d}: {f_err}", file=sys.stderr)
            return

        map_id = int(map_target)
        ruby.g.game_map.setup(map_id)
        mw = int(ruby.g.game_map.width()) * 32
        mh = int(ruby.g.game_map.height()) * 32
        if teleport_spec is not None:
            _, tx, ty, tdir = teleport_spec
            ruby.g.game_player.moveto(tx, ty)
            ruby.g.game_player.set_direction(tdir)
        else:
            ruby.g.game_player._transparent = True
        ruby.g.game_map._display_x = 0.0
        ruby.g.game_map._display_y = 0.0
        spriteset = shared_namespace["Spriteset_Map"]()
        spriteset.update()
        core.Graphics.render_offscreen_png(mw, mh, out_dest)
        spriteset.dispose()
        return

    if teleport_spec is not None:
        t_mid, tx, ty, tdir = teleport_spec

        def _boot_teleported() -> None:
            sm = shared_namespace["SceneManager"]
            dm = shared_namespace["DataManager"]
            dm.init()
            dm.setup_new_game()
            ruby.g.game_map.setup(t_mid)
            ruby.g.game_player.moveto(tx, ty)
            ruby.g.game_player.set_direction(tdir)
            ruby.g.game_player.center(tx, ty)
            sm.goto(shared_namespace["Scene_Map"])
            while sm.scene() is not None:
                sm.scene().main()

        rgss.rgss_main(_boot_teleported)
        return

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
    p.add_argument(
        "--download-rtp",
        action="store_true",
        help="Download and unpack the RPG Maker VX Ace RTP into .rtp/ and exit",
    )
    p.add_argument(
        "--render-map",
        nargs="+",
        metavar=("MAP_ID_OR_ALL", "OUT_PATH"),
        default=None,
        help="Render one map or 'all' maps (1:1 full pixel size) to PNG(s) and exit (e.g. --render-map all .tmp/baseline_maps)",
    )
    p.add_argument(
        "--teleport",
        metavar="MAP,X,Y[,DIR]",
        default=None,
        help="Boot directly onto MAP at (X, Y) (e.g. --teleport 1,9,7)",
    )
    p.add_argument(
        "--mods",
        nargs="?",
        const="default",
        default=None,
        metavar="MODS",
        help="Enable optional enhancements (default: ao,shadows,turbo,zoom; or comma-separated / 'all')",
    )
    p.add_argument(
        "--list-mods",
        action="store_true",
        help="List all available --mods enhancements and exit",
    )
    return p


def main():
    parser = _build_parser()
    args = parser.parse_args()

    if args.list_mods:
        from engine.mods import DEFAULT_MODS, MOD_SPECS

        print("Available --mods:")
        for m_name, m_desc in MOD_SPECS.items():
            tag = " [in --mods default]" if m_name in DEFAULT_MODS else ""
            print(f"  - {m_name:<8} {m_desc}{tag}")
        return

    if args.mods is not None:
        from engine import mods

        enabled_list = mods.configure(args.mods)
        if enabled_list:
            print(f"[Mods] Enabled: {', '.join(enabled_list)}")

    if args.download_rtp:
        from engine.rgss.rtp import ensure_rtp

        ensure_rtp(force_download=True)
        return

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

    # Ensure RTP is downloaded/cached before opening the SDL2 window
    if game_dir:
        from engine.rgss.rtp import ensure_rtp

        ensure_rtp(game_dir)

    scripts_dir = _prepare_game_scripts(
        game_dir, rebuild=args.rebuild, explicit_game=bool(raw_game)
    )

    if args.transpile_only:
        print(f"[SnakeOil] Scripts ready at: {scripts_dir}")
        return

    import engine.core  # opens SDL2 window & renderer
    import engine.crash_log as crash_log
    from engine.debug_stub import reset_log as reset_stub_log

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

    # Initialize the audio engine (SDL_mixer) unless batch-rendering maps.
    if not args.render_map:
        from engine.core import audio
        audio.init()

    render_map_spec = None
    if args.render_map:
        raw_target = args.render_map[0].strip()
        if raw_target.lower() == "all":
            out_p = args.render_map[1] if len(args.render_map) > 1 else ".tmp/baseline_maps"
            render_map_spec = ("all", out_p)
        else:
            mid = int(raw_target)
            out_p = args.render_map[1] if len(args.render_map) > 1 else f"map_{mid:03d}.png"
            render_map_spec = (mid, out_p)

    teleport_spec = None
    if args.teleport:
        parts = [int(p.strip()) for p in args.teleport.split(",")]
        teleport_spec = (
            parts[0],
            parts[1],
            parts[2],
            parts[3] if len(parts) > 3 else 2,
        )

    # Load all transpiled scripts and run the game loop.
    load_scripts(
        scripts_dir=scripts_dir,
        load_state_path=args.load_state,
        render_map_spec=render_map_spec,
        teleport_spec=teleport_spec,
    )


if __name__ == "__main__":
    main()
