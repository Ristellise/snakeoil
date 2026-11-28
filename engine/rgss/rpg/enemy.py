"""RPG::Enemy, RPG::Enemy::Action, and RPG::Enemy::DropItem.

Mirrored from ``.tmp/rgss/gc_rpg_enemy*.html``.
"""

from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyObject

from .base_item import RPG__BaseItem


class RPG__Enemy(RPG__BaseItem):
    attr_accessor(
        'battler_name',
        'battler_hue',
        'params',
        'exp',
        'gold',
        'drop_items',
        'actions',
    )

    class DropItem(RubyObject):
        attr_accessor('kind', 'data_id', 'denominator')

        def __init__(self) -> None:
            self._kind = 0
            self._data_id = 1
            self._denominator = 1

    class Action(RubyObject):
        attr_accessor(
            'skill_id',
            'condition_type',
            'condition_param1',
            'condition_param2',
            'rating',
        )

        def __init__(self) -> None:
            self._skill_id = 1
            self._condition_type = 0
            self._condition_param1 = 0
            self._condition_param2 = 0
            self._rating = 5

    def __init__(self) -> None:
        super().__init__()
        self._battler_name = ''
        self._battler_hue = 0
        self._params = Array([100, 0, 10, 10, 10, 10, 10, 10])
        self._exp = 0
        self._gold = 0
        self._drop_items = Array([RPG__Enemy.DropItem() for _ in range(3)])
        self._actions = Array([RPG__Enemy.Action()])
