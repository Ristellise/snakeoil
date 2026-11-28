"""RPG::EquipItem — superclass of weapons and armor.

Definition mirrored from the RGSS3 helpfile (``gc_rpg_equipitem.html``).
"""

from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor

from .base_item import RPG__BaseItem


class RPG__EquipItem(RPG__BaseItem):
    attr_accessor('price', 'etype_id', 'params')

    def __init__(self) -> None:
        super().__init__()
        self._price = 0
        self._etype_id = 0
        self._params = Array([0] * 8)
