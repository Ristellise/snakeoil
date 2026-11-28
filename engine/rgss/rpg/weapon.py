"""RPG::Weapon — the data class for weapons.

Definition mirrored from the RGSS3 helpfile (``gc_rpg_weapon.html``).
"""

from engine.ruby.macros import attr_accessor

from .base_item import RPG__BaseItem
from .equip_item import RPG__EquipItem


class RPG__Weapon(RPG__EquipItem):
    attr_accessor('wtype_id', 'animation_id')

    def __init__(self) -> None:
        super().__init__()
        self._wtype_id = 0
        self._animation_id = 0
        self._features.push(RPG__BaseItem.Feature(31, 1, 0))
        self._features.push(RPG__BaseItem.Feature(22, 0, 0))

    def performance(self) -> int:
        # Ruby: params[2] + params[4] + params.inject(0) {|r, v| r += v }
        p = self._params
        return p[2] + p[4] + sum(p)
