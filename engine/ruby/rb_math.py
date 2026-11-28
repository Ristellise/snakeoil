"""Ruby ``Math`` module — Python's ``math`` with Ruby-compatible constants.

Ruby 1.9's ``Math`` module function names match Python's ``math`` module
exactly (``cos``, ``sin``, ``sqrt``, ``hypot``, ``asin``, ``log``, ``exp``,
``atan2``, ``frexp``/``ldexp``, ``erf``/``erfc``, the hyperbolic family, …).
The only mismatch is constant casing: Ruby spells them ``Math::PI`` and
``Math::E`` (uppercase) while Python uses ``math.pi`` / ``math.e``.

The transpiler turns ``Math::PI`` into ``Math.PI`` (scope resolution ``::``
becomes ``.``), so we expose a module-like object that carries every
``math`` function plus uppercase ``PI`` / ``E`` aliases. Verified against
``.tmp/rgss/sm_math.html``.
"""

import math as _math
import types as _types

Math = _types.ModuleType("Math")

# Re-export every public attribute of Python's math module. Ruby's Math
# function names line up 1:1; any extra Python-only functions are harmless.
for _name in dir(_math):
    if not _name.startswith("__"):
        setattr(Math, _name, getattr(_math, _name))

# Ruby uses uppercase constant names; Python's math uses lowercase.
Math.PI = _math.pi
Math.E = _math.e

del _name
