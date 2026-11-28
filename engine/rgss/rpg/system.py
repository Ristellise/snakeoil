"""RPG::System, RPG::System::Terms, RPG::System::TestBattler, RPG::System::Vehicle.

Mirrored from ``.tmp/rgss/gc_rpg_system*.html``.
"""

from engine.builtin import Tone
from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyObject


class RPG__System(RubyObject):
    attr_accessor(
        'game_title',
        'version_id',
        'japanese',
        'party_members',
        'currency_unit',
        'skill_types',
        'weapon_types',
        'armor_types',
        'elements',
        'switches',
        'variables',
        'boat',
        'ship',
        'airship',
        'title1_name',
        'title2_name',
        'opt_draw_title',
        'opt_use_midi',
        'opt_transparent',
        'opt_followers',
        'opt_slip_death',
        'opt_floor_death',
        'opt_display_tp',
        'opt_extra_exp',
        'window_tone',
        'title_bgm',
        'battle_bgm',
        'battle_end_me',
        'gameover_me',
        'sounds',
        'test_battlers',
        'test_troop_id',
        'start_map_id',
        'start_x',
        'start_y',
        'terms',
        'battleback1_name',
        'battleback2_name',
        'battler_name',
        'battler_hue',
        'edit_map_id',
    )

    class Terms(RubyObject):
        attr_accessor('basic', 'params', 'etypes', 'commands')

        def __init__(self) -> None:
            self._basic = Array([''] * 8)
            self._params = Array([''] * 8)
            self._etypes = Array([''] * 5)
            self._commands = Array([''] * 23)

    class TestBattler(RubyObject):
        attr_accessor('actor_id', 'level', 'equips')

        def __init__(self) -> None:
            self._actor_id = 1
            self._level = 1
            self._equips = Array([0, 0, 0, 0, 0])

    class Vehicle(RubyObject):
        attr_accessor(
            'character_name',
            'character_index',
            'bgm',
            'start_map_id',
            'start_x',
            'start_y',
        )

        def __init__(self) -> None:
            from engine.rgss.mocks import RPG

            self._character_name = ''
            self._character_index = 0
            self._bgm = RPG.BGM()
            self._start_map_id = 0
            self._start_x = 0
            self._start_y = 0

    def __init__(self) -> None:
        from engine.rgss.mocks import RPG

        self._game_title = ''
        self._version_id = 0
        self._japanese = True
        self._party_members = Array([1])
        self._currency_unit = ''
        self._elements = Array([None, ''])
        self._skill_types = Array([None, ''])
        self._weapon_types = Array([None, ''])
        self._armor_types = Array([None, ''])
        self._switches = Array([None, ''])
        self._variables = Array([None, ''])
        self._boat = RPG__System.Vehicle()
        self._ship = RPG__System.Vehicle()
        self._airship = RPG__System.Vehicle()
        self._title1_name = ''
        self._title2_name = ''
        self._opt_draw_title = True
        self._opt_use_midi = False
        self._opt_transparent = False
        self._opt_followers = True
        self._opt_slip_death = False
        self._opt_floor_death = False
        self._opt_display_tp = True
        self._opt_extra_exp = False
        self._window_tone = Tone(0, 0, 0)
        self._title_bgm = RPG.BGM()
        self._battle_bgm = RPG.BGM()
        self._battle_end_me = RPG.ME()
        self._gameover_me = RPG.ME()
        self._sounds = Array([RPG.SE() for _ in range(24)])
        self._test_battlers = Array()
        self._test_troop_id = 1
        self._start_map_id = 1
        self._start_x = 0
        self._start_y = 0
        self._terms = RPG__System.Terms()
        self._battleback1_name = ''
        self._battleback2_name = ''
        self._battler_name = ''
        self._battler_hue = 0
        self._edit_map_id = 1
