"""Command-line argument parser and ``main()`` entry point for SnakeOil."""

from __future__ import annotations

import argparse
import os

from .project import discover_games, prepare_game_scripts, resolve_game_dir
from .runner import load_scripts


def build_parser() -> argparse.ArgumentParser:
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


def main() -> None:
    parser = build_parser()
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
        games = discover_games()
        if not games:
            print("No games found in tests/.")
        else:
            print("Discovered games:")
            for gpath in games:
                print(f"  - {gpath}")
        return

    raw_game = args.game_flag or args.game_path
    game_dir = resolve_game_dir(raw_game)

    # Ensure RTP is downloaded/cached before opening the SDL2 window
    if game_dir:
        from engine.rgss.rtp import ensure_rtp

        ensure_rtp(game_dir)

    scripts_dir = prepare_game_scripts(
        game_dir, rebuild=args.rebuild, explicit_game=bool(raw_game)
    )

    if args.transpile_only:
        print(f"[SnakeOil] Scripts ready at: {scripts_dir}")
        return

    import engine.crash_log as crash_log
    from engine.core.graphics import Graphics
    from engine.debug_stub import reset_log as reset_stub_log

    Graphics.ensure_init()

    print("SnakeOil Engine Starting...")
    crash_log.start_log()
    reset_stub_log()

    if game_dir:
        from engine.rgss import archive
        archive.init(game_dir)

    if args.tas is not None:
        from engine.core.input import set_tas
        from engine.tas import TASPlayer

        set_tas(TASPlayer(args.tas))
        print(f"WINPID {os.getpid()}", flush=True)

    # Initialize the audio engine (Urusai / SoLoud) unless batch-rendering maps.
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


