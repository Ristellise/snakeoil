# Transpiled by SnakeOil
_base_Game_BaseItem = globals().get('Game_BaseItem', RubyObject)

class Game_BaseItem(_base_Game_BaseItem):

    def __init__(self):
        self._class_ = None
        self._item_id = 0

    def is_skill_is(self):
        return self._class_ == RPG.Skill

    def is_item_is(self):
        return self._class_ == RPG.Item

    def is_weapon_is(self):
        return self._class_ == RPG.Weapon

    def is_armor_is(self):
        return self._class_ == RPG.Armor

    def is_nil_is(self):
        return self._class_ == None

    def object(self):
        if _ruby_truthy(self.is_skill_is()):
            return g.data_skills[self._item_id]
        if _ruby_truthy(self.is_item_is()):
            return g.data_items[self._item_id]
        if _ruby_truthy(self.is_weapon_is()):
            return g.data_weapons[self._item_id]
        if _ruby_truthy(self.is_armor_is()):
            return g.data_armors[self._item_id]
        return None

    def set_object(self, item):
        self._class_ = item.class_() if _ruby_truthy(item) else None
        self._item_id = item.id() if _ruby_truthy(item) else 0

    def set_equip(self, is_weapon, item_id):
        self._class_ = RPG.Weapon if _ruby_truthy(is_weapon) else RPG.Armor
        self._item_id = item_id
Game_BaseItem = _reopen_class(Game_BaseItem, _base_Game_BaseItem)