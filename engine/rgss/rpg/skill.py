"""RPG::Skill — the data class for skills.

Definition mirrored from the RGSS3 helpfile (``gc_rpg_skill.html``).
"""

from engine.ruby.macros import attr_accessor

from .usable_item import RPG__UsableItem


class RPG__Skill(RPG__UsableItem):
    attr_accessor('stype_id', 'mp_cost', 'tp_cost', 'message1', 'message2',
                  'required_wtype_id1', 'required_wtype_id2')

    def __init__(self) -> None:
        super().__init__()
        self._scope = 1
        self._stype_id = 1
        self._mp_cost = 0
        self._tp_cost = 0
        self._message1 = ''
        self._message2 = ''
        self._required_wtype_id1 = 0
        self._required_wtype_id2 = 0
