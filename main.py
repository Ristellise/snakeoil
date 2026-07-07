import os
import sys

# Ensure we can import our engine
sys.path.append(os.getcwd())

import engine.core as RGSS
import engine.core as core
import engine.ruby as ruby
import engine.rgss as rgss
import engine.builtin as builtin
import engine.crash_log as crash_log
from engine.debug_stub import reset_log as reset_stub_log
from engine.win32 import Win32API


def load_scripts():
    scripts_dir = "game_data"
    if not os.path.exists(scripts_dir):
        print(f"Directory {scripts_dir} not found.")
        return

    # Unified shared namespace
    shared_namespace = {
        "_RGSS": core,
        "Win32API": Win32API,
        # --- RGSS engine classes (as globals so scripts can reopen them) ---
        "Bitmap": core.Bitmap,
        "Sprite": core.Sprite,
        "Viewport": core.Viewport,
        "Window": core.Window,
        "Plane": core.Plane,
        "Graphics": core.Graphics,
        "Input": core.Input,
        "Font": core.Font,
        # --- Ruby stdlib (engine.ruby) ---
        "g": ruby.g,
        "Hash": ruby.Hash,
        "Array": ruby.Array,
        "RubyString": ruby.RubyString,
        "RE_MATCH": ruby.RE_MATCH,
        "sprintf": ruby.sprintf,
        "loop": ruby.loop,
        "_rescue": ruby._rescue,
        "_aset": ruby._aset,
        "_ruby_truthy": ruby._ruby_truthy,
        "_const_get": ruby._const_get,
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
        "Struct": ruby.Struct,
        "instance_eval": ruby.instance_eval,
        "class_eval": ruby.class_eval,
        "module_eval": ruby.module_eval,
        "define_method": ruby.define_method,
        # --- RGSS engine (engine.rgss) ---
        "load_data": rgss.load_data,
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
        # --- Builtins (Rect, Color, Tone, Table) ---
        **builtin.__dict__,
    }

    # Sort files to ensure predictable execution order
    files = sorted([f for f in os.listdir(scripts_dir) if f.endswith(".py")])

    error_count = 0
    for filename in files:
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


def main():
    print("SnakeOil Engine Starting...")
    crash_log.start_log()
    reset_stub_log()

    # Load all transpiled scripts. The last script (381_Main.py) calls
    # ``rgss_main(SceneManager.run)``, which runs the entire game loop.
    # ``rgss_main`` exits the process on crash or normal completion, so
    # there's no separate game loop here.
    load_scripts()


if __name__ == "__main__":
    main()
