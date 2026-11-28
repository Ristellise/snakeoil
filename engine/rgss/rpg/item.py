"""RPG::Item — the data class for items.

Definition mirrored from the RGSS3 helpfile (``gc_rpg_item.html``).
"""

from engine.ruby.macros import attr_accessor

from .usable_item import RPG__UsableItem


class RPG__Item(RPG__UsableItem):
    attr_accessor('itype_id', 'price', 'consumable')

    def __init__(self) -> None:
        super().__init__()
        self._scope = 7
        self._itype_id = 1
        self._price = 0
        self._consumable = True

    def key_item(self) -> bool:
        return self._itype_id == 2
