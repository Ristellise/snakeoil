"""Batch transpile all ``scripts/*.rb`` → ``game_data/*.py``.

Run:  ``python -m engine.transpiler``

Logging: writes a full DEBUG log to ``transpile.log`` and warnings/errors to
stderr. Set ``SNAKEOIL_LOG`` to raise the stderr level (e.g. ``DEBUG`` to see
per-file trace on screen too).
"""

from __future__ import annotations

import logging
import os

from . import SnakeOilTranspiler

_logger = logging.getLogger("snakeoil.transpiler")


def _setup_logging(log_path: str | None = None) -> None:
    """Configure logging: optional DEBUG file + warnings/errors to stderr."""
    logger = logging.getLogger("snakeoil.transpiler")
    for h in list(logger.handlers):
        logger.removeHandler(h)
        try:
            h.close()
        except Exception:
            pass
    logger.setLevel(logging.DEBUG)

    if log_path:
        os.makedirs(os.path.dirname(os.path.abspath(log_path)), exist_ok=True)
        fh = logging.FileHandler(log_path, mode="w", encoding="utf-8")
        fh.setLevel(logging.DEBUG)
        fh.setFormatter(
            logging.Formatter("%(asctime)s %(levelname)-7s %(message)s")
        )
        logger.addHandler(fh)

    # Stream handler: warnings/errors to stderr (level overridable via env).
    sh = logging.StreamHandler()
    sh.setLevel(os.environ.get("SNAKEOIL_LOG", "WARNING").upper())
    sh.setFormatter(logging.Formatter("%(levelname)-7s %(message)s"))
    logger.addHandler(sh)


def transpile_directory(
    scripts_dir: str = "scripts", output_dir: str = "game_data"
) -> int:
    """Transpile every ``.rb`` file in *scripts_dir* into *output_dir*.

    Returns the number of transpiled files.
    """
    parent = os.path.dirname(os.path.abspath(output_dir))
    log_file = (
        os.path.join(parent, "transpile.log")
        if os.path.basename(parent) == ".snakeoil"
        else None
    )
    _setup_logging(log_file)
    t = SnakeOilTranspiler()
    os.makedirs(scripts_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)

    files = sorted(f for f in os.listdir(scripts_dir) if f.endswith(".rb"))

    # --- Prescan pass: collect class constants from ALL files ---
    _logger.debug("prescan pass: %d files", len(files))
    for f in files:
        try:
            t.compile_file(os.path.join(scripts_dir, f))
        except Exception:
            pass  # prescan errors are non-fatal; real pass reports them

    # --- Real pass: generate output with full constant table ---
    _logger.debug("generate pass: %d files", len(files))
    count = 0
    for f in files:
        _logger.debug("transpiling %s", f)
        try:
            py_code = t.compile_file(os.path.join(scripts_dir, f))
            out_name = f.replace(".rb", ".py")
            with open(
                os.path.join(output_dir, out_name), "w", encoding="utf-8"
            ) as out:
                out.write(py_code)
            count += 1
        except Exception as e:
            _logger.error("failed to transpile %s: %s", f, e, exc_info=True)
    return count


def main() -> None:
    """CLI entry point for ``python -m engine.transpiler [scripts_dir] [output_dir]``."""
    import sys

    s_dir = sys.argv[1] if len(sys.argv) > 1 else "scripts"
    o_dir = sys.argv[2] if len(sys.argv) > 2 else "game_data"
    transpile_directory(s_dir, o_dir)


if __name__ == "__main__":
    main()
