"""Ruby ``GC`` module — thin wrapper over Python's ``gc``.

Per ``.tmp/rgss/sm_gc.html`` Ruby 1.9's ``GC`` exposes only three methods:
``start``, ``enable``, ``disable``. Aliasing Python's ``gc`` directly would
leak Python-only API (``get_objects``, ``set_threshold``, …) and give wrong
return semantics — Ruby's ``enable``/``disable`` return the *previous disabled
state* as a bool, while Python's return ``None``. So we wrap.

Only ``GC.start`` is actually used in the scripts (×1, ``004_Cache.rb:132``);
``enable``/``disable`` are included for completeness and helpfile fidelity.
"""

import gc as _gc

from .metaprogramming import RubyClassMeta


class GC(metaclass=RubyClassMeta):
    """Ruby ``GC`` module (class so Ruby ``module GC`` can reopen it)."""

    @staticmethod
    def start():
        """``GC.start`` — runs garbage collection. Returns ``nil``."""
        _gc.collect()
        return None

    @staticmethod
    def enable():
        """``GC.enable`` — enables GC. Returns previous disabled state (True if was disabled)."""
        prev_disabled = not _gc.isenabled()
        _gc.enable()
        return prev_disabled

    @staticmethod
    def disable():
        """``GC.disable`` — disables GC. Returns previous disabled state (True if was disabled)."""
        prev_disabled = not _gc.isenabled()
        _gc.disable()
        return prev_disabled


start = GC.start
enable = GC.enable
disable = GC.disable
