"""RPG::Event, RPG::Event::Page (+ Condition, Graphic), RPG::EventCommand,
RPG::MoveRoute, and RPG::MoveCommand.

Mirrored from ``.tmp/rgss/gc_rpg_event*.html`` and ``gc_rpg_move*.html``.
"""

from typing import Any

from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyObject


class RPG__EventCommand(RubyObject):
    attr_accessor('code', 'indent', 'parameters')

    def __init__(
        self, code: int = 0, indent: int = 0, parameters: Any = None
    ) -> None:
        self._code = code
        self._indent = indent
        self._parameters = Array(parameters) if parameters is not None else Array()


class RPG__MoveCommand(RubyObject):
    attr_accessor('code', 'parameters')

    def __init__(self, code: int = 0, parameters: Any = None) -> None:
        self._code = code
        self._parameters = Array(parameters) if parameters is not None else Array()


class RPG__MoveRoute(RubyObject):
    attr_accessor('repeat', 'skippable', 'wait', 'list')

    def __init__(self) -> None:
        self._repeat = True
        self._skippable = False
        self._wait = False
        self._list = Array([RPG__MoveCommand()])


class RPG__Event(RubyObject):
    attr_accessor('id', 'name', 'x', 'y', 'pages')

    class Page(RubyObject):
        attr_accessor(
            'condition',
            'graphic',
            'move_type',
            'move_speed',
            'move_frequency',
            'move_route',
            'walk_anime',
            'step_anime',
            'direction_fix',
            'through',
            'priority_type',
            'trigger',
            'list',
        )

        class Condition(RubyObject):
            attr_accessor(
                'switch1_valid',
                'switch2_valid',
                'variable_valid',
                'self_switch_valid',
                'item_valid',
                'actor_valid',
                'switch1_id',
                'switch2_id',
                'variable_id',
                'variable_value',
                'self_switch_ch',
                'item_id',
                'actor_id',
            )

            def __init__(self) -> None:
                self._switch1_valid = False
                self._switch2_valid = False
                self._variable_valid = False
                self._self_switch_valid = False
                self._item_valid = False
                self._actor_valid = False
                self._switch1_id = 1
                self._switch2_id = 1
                self._variable_id = 1
                self._variable_value = 0
                self._self_switch_ch = 'A'
                self._item_id = 1
                self._actor_id = 1

        class Graphic(RubyObject):
            attr_accessor(
                'tile_id',
                'character_name',
                'character_index',
                'direction',
                'pattern',
            )

            def __init__(self) -> None:
                self._tile_id = 0
                self._character_name = ''
                self._character_index = 0
                self._direction = 2
                self._pattern = 0

        def __init__(self) -> None:
            self._condition = RPG__Event.Page.Condition()
            self._graphic = RPG__Event.Page.Graphic()
            self._move_type = 0
            self._move_speed = 3
            self._move_frequency = 3
            self._move_route = RPG__MoveRoute()
            self._walk_anime = True
            self._step_anime = False
            self._direction_fix = False
            self._through = False
            self._priority_type = 0
            self._trigger = 0
            self._list = Array([RPG__EventCommand()])

    def __init__(self, x: int = 0, y: int = 0) -> None:
        self._id = 0
        self._name = ''
        self._x = x
        self._y = y
        self._pages = Array([RPG__Event.Page()])
