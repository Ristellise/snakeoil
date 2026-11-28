"""RPG::State — the data class for states.

Definition mirrored from the RGSS3 helpfile (``gc_rpg_state.html``).
Superclass: ``RPG::BaseItem``.

Pre-defined here (rather than left to scripts) so that:
- scripts reopening ``class RPG::State`` (e.g. 168_ステート_ターンフレーム,
  which defines it *bare* with no superclass) pick up ``RPG::BaseItem``
  inheritance, and thus inherit methods added to ``RPG::BaseItem`` by other
  scripts (e.g. ``f_limit_param`` from 330_星潟_限界突破).
- ``load_data`` reconstructs Marshal objects into real ``RPG__State`` instances
  (via ``RUBY_CLASS_REGISTRY``) instead of generic proxies, so ``isinstance``
  and reopened methods work directly.
"""

from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor

from .base_item import RPG__BaseItem


class RPG__State(RPG__BaseItem):
    attr_accessor(
        'restriction', 'priority', 'remove_at_battle_end',
        'remove_by_restriction', 'auto_removal_timing', 'min_turns',
        'max_turns', 'remove_by_damage', 'chance_by_damage',
        'remove_by_walking', 'steps_to_remove', 'message1', 'message2',
        'message3', 'message4',
    )

    def __init__(self) -> None:
        super().__init__()
        self._restriction = 0
        self._priority = 50
        self._remove_at_battle_end = False
        self._remove_by_restriction = False
        self._auto_removal_timing = 0
        self._min_turns = 1
        self._max_turns = 1
        self._remove_by_damage = False
        self._chance_by_damage = 100
        self._remove_by_walking = False
        self._steps_to_remove = 100
        self._message1 = ''
        self._message2 = ''
        self._message3 = ''
        self._message4 = ''
