"""RPG::Class — the data class for classes.

Definition mirrored from the RGSS3 helpfile (``gc_rpg_class.html``).
Superclass: ``RPG::BaseItem``.

The module is named ``klass`` (not ``class``) because ``class`` is a Python
keyword and cannot be used in an ``import`` statement (``from .class import …``
is a syntax error). The class itself is still ``RPG__Class``.

Pre-defined here so ``load_data`` reconstructs Marshal objects into real
``RPG__Class`` instances (via ``RUBY_CLASS_REGISTRY``) and so methods added to
``RPG::BaseItem`` by scripts (e.g. ``f_limit_param``) are inherited.
``Game_Actor#feature_objects`` includes ``self.class`` (an ``RPG::Class``), so
without this the actor setup path crashes.
"""

from typing import Any

from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyObject

from .base_item import RPG__BaseItem


class RPG__Class(RPG__BaseItem):
    attr_accessor('exp_params', 'params', 'learnings')

    class Learning(RubyObject):
        attr_accessor('level', 'skill_id', 'note')

        def __init__(self) -> None:
            self._level = 1
            self._skill_id = 1
            self._note = ''

    def __init__(self) -> None:
        super().__init__()
        self._exp_params = Array([30, 20, 30, 30])
        # Helpfile: Table.new(8, 100). No script calls RPG::Class.new, and
        # load_data overwrites this with the real Table, so a plain Array
        # default is safe here.
        self._params = Array([0] * 8)
        self._learnings = Array()

    def exp_for_level(self, level: Any) -> int:
        # Native RPG::Class method (RGSS3 helpfile gc_rpg_class.html).
        # No script defines RPG::Class, so the engine must provide this —
        # Game_Actor#exp_for_level delegates to self.class.exp_for_level.
        lv = float(level)
        basis = float(self._exp_params[0])
        extra = float(self._exp_params[1])
        acc_a = float(self._exp_params[2])
        acc_b = float(self._exp_params[3])
        r = (
            basis * ((lv - 1) ** (0.9 + acc_a / 250)) * lv * (lv + 1)
            / (6 + lv ** 2 / 50 / acc_b) + (lv - 1) * extra
        )
        return int(round(r))
