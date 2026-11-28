"""RPG::Animation, RPG::Animation::Frame, and RPG::Animation::Timing.

Mirrored from ``.tmp/rgss/gc_rpg_animation*.html``.
"""

from engine.builtin import Color, Table
from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyObject


class RPG__Animation(RubyObject):
    attr_accessor(
        'id',
        'name',
        'animation1_name',
        'animation1_hue',
        'animation2_name',
        'animation2_hue',
        'position',
        'frame_max',
        'frames',
        'timings',
    )

    class Frame(RubyObject):
        attr_accessor('cell_max', 'cell_data')

        def __init__(self) -> None:
            self._cell_max = 0
            self._cell_data = Table(0, 0)

    class Timing(RubyObject):
        attr_accessor('frame', 'se', 'flash_scope', 'flash_color', 'flash_duration')

        def __init__(self) -> None:
            from engine.rgss.mocks import RPG

            self._frame = 0
            self._se = RPG.SE('', 80)
            self._flash_scope = 0
            self._flash_color = Color(255, 255, 255, 255)
            self._flash_duration = 5

    def __init__(self) -> None:
        self._id = 0
        self._name = ''
        self._animation1_name = ''
        self._animation1_hue = 0
        self._animation2_name = ''
        self._animation2_hue = 0
        self._position = 1
        self._frame_max = 1
        self._frames = Array([RPG__Animation.Frame()])
        self._timings = Array()

    def to_screen_is(self) -> bool:
        return self._position == 3

    to_screen = to_screen_is
