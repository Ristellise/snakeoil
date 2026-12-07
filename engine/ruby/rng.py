"""Ruby ``Kernel#rand`` / ``srand`` and deterministic session seed tracking."""

from __future__ import annotations

import os as _os
import random as _random
from typing import Any

_initial_seed: int = int.from_bytes(_os.urandom(4), "big")
_seed: int = _initial_seed
_random.seed(_initial_seed)


def get_initial_seed() -> int:
    """Return the initial RNG seed used for this session."""
    return _initial_seed


def set_initial_seed(seed: int) -> None:
    """Set and apply the initial RNG seed for deterministic replay."""
    global _initial_seed, _seed
    _initial_seed = int(seed)
    _seed = _initial_seed
    _random.seed(_initial_seed)


def rand(max: Any = None) -> Any:
    """Ruby ``Kernel#rand``.

    - ``rand()`` → float in [0.0, 1.0)
    - ``rand(n)`` → integer in [0, n) if n is an integer
    - ``rand(f)`` → float in [0.0, f) if f is a float
    """
    if max is None:
        return _random.random()
    if isinstance(max, float):
        return _random.uniform(0, max)
    n = int(max)
    if n <= 0:
        return _random.random()
    return _random.randint(0, n - 1)


def srand(seed: int = 0) -> int:
    """Ruby ``Kernel#srand`` — seed the RNG, return the previous seed."""
    global _seed
    old = _seed
    _seed = int(seed)
    _random.seed(_seed)
    return old


