"""RPG::UsableItem and inner classes RPG::UsableItem::Damage / ::Effect.

Superclass of Skill and Item. Defines ~15 scope/occasion/hit-type predicate
methods and the Damage/Effect inner data classes.
Definition mirrored from the RGSS3 helpfile (``gc_rpg_usableitem.html``,
``gc_rpg_usableitem_damage.html``, ``gc_rpg_usableitem_effect.html``).

Predicate methods are defined without the ``?`` suffix (e.g. ``for_opponent``
not ``for_opponent?``); the transpiler converts ``foo?`` → ``foo_is()`` and
``RubyObject.__getattr__`` remaps ``foo_is`` → ``foo`` via ``_remap_bang_is``.
"""

from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyObject

from .base_item import RPG__BaseItem


class RPG__UsableItem(RPG__BaseItem):
    attr_accessor('scope', 'occasion', 'speed', 'success_rate', 'repeats',
                  'tp_gain', 'hit_type', 'animation_id', 'damage', 'effects')

    def __init__(self) -> None:
        super().__init__()
        self._scope = 0
        self._occasion = 0
        self._speed = 0
        self._success_rate = 100
        self._repeats = 1
        self._tp_gain = 0
        self._hit_type = 0
        self._animation_id = 0
        self._damage = RPG__UsableItem.Damage()
        self._effects = Array()

    # --- scope predicates ---
    def for_opponent(self) -> bool:
        return self._scope in (1, 2, 3, 4, 5, 6)

    def for_friend(self) -> bool:
        return self._scope in (7, 8, 9, 10, 11)

    def for_dead_friend(self) -> bool:
        return self._scope in (9, 10)

    def for_user(self) -> bool:
        return self._scope == 11

    def for_one(self) -> bool:
        return self._scope in (1, 3, 7, 9, 11)

    def for_random(self) -> bool:
        return self._scope in (3, 4, 5, 6)

    def number_of_targets(self) -> int:
        return self._scope - 2 if self.for_random() else 0

    def for_all(self) -> bool:
        return self._scope in (2, 8, 10)

    def need_selection(self) -> bool:
        return self._scope in (1, 7, 9)

    # --- occasion predicates ---
    def battle_ok(self) -> bool:
        return self._occasion in (0, 1)

    def menu_ok(self) -> bool:
        return self._occasion in (0, 2)

    # --- hit_type predicates ---
    def certain(self) -> bool:
        return self._hit_type == 0

    def physical(self) -> bool:
        return self._hit_type == 1

    def magical(self) -> bool:
        return self._hit_type == 2

    class Damage(RubyObject):
        attr_accessor('type', 'element_id', 'formula', 'variance', 'critical')

        def __init__(self) -> None:
            self._type = 0
            self._element_id = 0
            self._formula = '0'
            self._variance = 20
            self._critical = False

        def none(self) -> bool:
            return self._type == 0

        def to_hp(self) -> bool:
            return self._type in (1, 3, 5)

        def to_mp(self) -> bool:
            return self._type in (2, 4, 6)

        def recover(self) -> bool:
            return self._type in (3, 4)

        def drain(self) -> bool:
            return self._type in (5, 6)

        def sign(self) -> int:
            return -1 if self.recover() else 1

        def eval(self, a: object, b: object, v: object) -> int:
            # Ruby: [Kernel.eval(@formula), 0].max * sign rescue 0
            # ruby_eval transpiles the Ruby formula string and runs it in this
            # frame's locals (a, b, v are in scope). Lazy import avoids any
            # import-time coupling to the transpiler.
            try:
                from engine.ruby.functions import ruby_eval
                result = ruby_eval(self._formula)
                return max(result, 0) * self.sign()
            except Exception:
                return 0

    class Effect(RubyObject):
        attr_accessor('code', 'data_id', 'value1', 'value2')

        def __init__(self, code: int = 0, data_id: int = 0,
                     value1: object = 0, value2: object = 0) -> None:
            self._code = code
            self._data_id = data_id
            self._value1 = value1
            self._value2 = value2
