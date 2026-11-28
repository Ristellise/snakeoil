"""RPG::Tileset and RPG::CommonEvent.

Mirrored from ``.tmp/rgss/gc_rpg_tileset.html`` and ``gc_rpg_commonevent.html``.
"""

from engine.builtin import Table
from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyObject

from .event import RPG__EventCommand


class RPG__Tileset(RubyObject):
    attr_accessor('id', 'mode', 'name', 'tileset_names', 'flags', 'note')

    def __init__(self) -> None:
        self._id = 0
        self._mode = 1
        self._name = ''
        self._tileset_names = Array([''] * 9)
        self._flags = Table(8192)
        self._note = ''


class RPG__CommonEvent(RubyObject):
    attr_accessor('id', 'name', 'trigger', 'switch_id', 'list')

    def __init__(self) -> None:
        self._id = 0
        self._name = ''
        self._trigger = 0
        self._switch_id = 1
        self._list = Array([RPG__EventCommand()])

    def autorun_is(self) -> bool:
        return self._trigger == 1

    autorun = autorun_is

    def parallel_is(self) -> bool:
        return self._trigger == 2

    parallel = parallel_is
