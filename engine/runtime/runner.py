"""Script execution, savestate/teleport boot hooks, and headless map rendering."""

from __future__ import annotations

import os
import sys


def load_scripts(
    scripts_dir: str = "game_data",
    load_state_path: str | None = None,
    render_map_spec: tuple[int, str] | None = None,
    teleport_spec: tuple[int, int, int, int] | None = None,
):
    import engine.core as core
    import engine.crash_log as crash_log
    import engine.rgss as rgss
    import engine.ruby as ruby
    from engine.core import _state as _core_state
    from engine.runtime import build_script_namespace

    if not os.path.exists(scripts_dir):
        print(f"Directory {scripts_dir} not found.")
        return

    shared_namespace = build_script_namespace(include_rgss=True)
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
            with open(filepath, encoding="utf-8") as f:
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


