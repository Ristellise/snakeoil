"""RPG::Map, RPG::Map::Encounter, and RPG::MapInfo.

Mirrored from ``.tmp/rgss/gc_rpg_map*.html``.
"""

from engine.builtin import Table
from engine.ruby.array import Array
from engine.ruby.hash import Hash
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyObject


class RPG__Map(RubyObject):
    attr_accessor(
        'display_name',
        'tileset_id',
        'width',
        'height',
        'scroll_type',
        'specify_battleback',
        'battleback1_name',
        'battleback2_name',
        'battleback_floor_name',
        'battleback_wall_name',
        'autoplay_bgm',
        'bgm',
        'autoplay_bgs',
        'bgs',
        'disable_dashing',
        'encounter_list',
        'encounter_step',
        'parallax_name',
        'parallax_loop_x',
        'parallax_loop_y',
        'parallax_sx',
        'parallax_sy',
        'parallax_show',
        'note',
        'data',
        'events',
    )

    class Encounter(RubyObject):
        attr_accessor('troop_id', 'weight', 'region_set')

        def __init__(self) -> None:
            self._troop_id = 1
            self._weight = 10
            self._region_set = Array()

    def __init__(self, width: int = 17, height: int = 13) -> None:
        from engine.rgss.mocks import RPG

        self._display_name = ''
        self._tileset_id = 1
        self._width = width
        self._height = height
        self._scroll_type = 0
        self._specify_battleback = False
        self._battleback1_name = ''
        self._battleback2_name = ''
        self._battleback_floor_name = ''
        self._battleback_wall_name = ''
        self._autoplay_bgm = False
        self._bgm = RPG.BGM()
        self._autoplay_bgs = False
        self._bgs = RPG.BGS('', 80)
        self._disable_dashing = False
        self._encounter_list = Array()
        self._encounter_step = 30
        self._parallax_name = ''
        self._parallax_loop_x = False
        self._parallax_loop_y = False
        self._parallax_sx = 0
        self._parallax_sy = 0
        self._parallax_show = False
        self._note = ''
        self._data = Table(width, height, 4)
        self._events = Hash()


class RPG__MapInfo(RubyObject):
    attr_accessor('name', 'parent_id', 'order', 'expanded', 'scroll_x', 'scroll_y')

    def __init__(self) -> None:
        self._name = ''
        self._parent_id = 0
        self._order = 0
        self._expanded = False
        self._scroll_x = 0
        self._scroll_y = 0
