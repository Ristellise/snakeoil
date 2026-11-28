"""RPG::BaseItem and RPG::BaseItem::Feature.

Superclass of actor, class, skill, item, weapon, armor, enemy, and state.
Definition mirrored from the RGSS3 helpfile (``.tmp/rgss/gc_rpg_baseitem.html``).

The class name ``RPG__BaseItem`` is the transpiler's mangled flat name for
``RPG::BaseItem`` — scripts that reopen ``RPG::BaseItem`` emit
``globals().get('RPG__BaseItem', RubyObject)`` as the base, so this name MUST
exist in the shared namespace before scripts load.
"""

from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyObject


class RPG__BaseItem(RubyObject):
    attr_accessor('id', 'name', 'icon_index', 'description', 'features', 'note')

    def __init__(self) -> None:
        self._id = 0
        self._name = ''
        self._icon_index = 0
        self._description = ''
        self._features = Array()
        self._note = ''

    class Feature(RubyObject):
        attr_accessor('code', 'data_id', 'value')

        def __init__(self, code: int = 0, data_id: int = 0, value: int = 0) -> None:
            self._code = code
            self._data_id = data_id
            self._value = value
