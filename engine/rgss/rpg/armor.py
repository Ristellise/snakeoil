"""RPG::Armor — the data class for armor.

Definition mirrored from the RGSS3 helpfile (``gc_rpg_armor.html``).
"""

from engine.ruby.macros import attr_accessor

from .base_item import RPG__BaseItem
from .equip_item import RPG__EquipItem


class RPG__Armor(RPG__EquipItem):
    attr_accessor('atype_id')

    def __init__(self) -> None:
        super().__init__()
        self._atype_id = 0
        self._etype_id = 1
        self._features.push(RPG__BaseItem.Feature(22, 1, 0))

    def performance(self) -> int:
        # Ruby: params[3] + params[5] + params.inject(0) {|r, v| r += v }
        p = self._params
        return p[3] + p[5] + sum(p)
