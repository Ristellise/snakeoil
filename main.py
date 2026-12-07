"""SnakeOil — Cross-platform RPG Maker VX Ace (RGSS3 -> Python) runtime entry point."""

from __future__ import annotations

import os
import sys

sys.path.append(os.getcwd())

from engine.runtime import load_scripts, main

__all__ = ["load_scripts", "main"]

if __name__ == "__main__":
    main()
