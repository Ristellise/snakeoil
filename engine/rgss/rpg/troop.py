"""RPG::Troop, RPG::Troop::Member, RPG::Troop::Page, and RPG::Troop::Page::Condition.

Mirrored from ``.tmp/rgss/gc_rpg_troop*.html``.
"""

from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyObject

from .event import RPG__EventCommand


class RPG__Troop(RubyObject):
    attr_accessor('id', 'name', 'members', 'pages')

    class Member(RubyObject):
        attr_accessor('enemy_id', 'x', 'y', 'hidden')

        def __init__(self) -> None:
            self._enemy_id = 1
            self._x = 0
            self._y = 0
            self._hidden = False

    class Page(RubyObject):
        attr_accessor('condition', 'span', 'list')

        class Condition(RubyObject):
            attr_accessor(
                'turn_ending',
                'turn_valid',
                'enemy_valid',
                'actor_valid',
                'switch_valid',
                'turn_a',
                'turn_b',
                'enemy_index',
                'enemy_hp',
                'actor_id',
                'actor_hp',
                'switch_id',
            )

            def __init__(self) -> None:
                self._turn_ending = False
                self._turn_valid = False
                self._enemy_valid = False
                self._actor_valid = False
                self._switch_valid = False
                self._turn_a = 0
                self._turn_b = 0
                self._enemy_index = 0
                self._enemy_hp = 50
                self._actor_id = 1
                self._actor_hp = 50
                self._switch_id = 1

        def __init__(self) -> None:
            self._condition = RPG__Troop.Page.Condition()
            self._span = 0
            self._list = Array([RPG__EventCommand()])

    def __init__(self) -> None:
        self._id = 0
        self._name = ''
        self._members = Array()
        self._pages = Array([RPG__Troop.Page()])
