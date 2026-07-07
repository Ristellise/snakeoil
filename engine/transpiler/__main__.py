"""Batch transpile all ``scripts/*.rb`` → ``game_data/*.py``.

Run:  ``python -m engine.transpiler``
"""

from __future__ import annotations

import os
import traceback

from . import SnakeOilTranspiler


def main() -> None:
    """Transpile every ``.rb`` file in ``scripts/`` into ``game_data/``."""
    t = SnakeOilTranspiler()
    if not os.path.exists("scripts"):
        os.makedirs("scripts")
    if not os.path.exists("game_data"):
        os.makedirs("game_data")

    files = sorted(f for f in os.listdir("scripts") if f.endswith(".rb"))

    # --- Prescan pass: collect class constants from ALL files ---
    # Constants defined in later files (e.g. via class reopening) must be
    # visible when transpiling earlier files. The _class_constants table
    # persists across files, so a first pass populates it fully.
    print("Prescanning for class constants...")
    for f in files:
        try:
            t.compile_file(os.path.join("scripts", f))
        except Exception:
            pass  # prescan errors are non-fatal; real pass reports them

    # --- Real pass: generate output with full constant table ---
    for f in files:
        print(f"Transpiling {f}...")
        try:
            py_code = t.compile_file(os.path.join("scripts", f))
            out_name = f.replace(".rb", ".py")
            with open(
                os.path.join("game_data", out_name), "w", encoding="utf-8"
            ) as out:
                out.write(py_code)
        except Exception as e:
            traceback.print_exc()
            print(f"Error transpiling {f}: {e}")


if __name__ == "__main__":
    main()
