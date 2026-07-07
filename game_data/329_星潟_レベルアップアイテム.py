# Transpiled by SnakeOil
_base_L_U_Item = globals().get('L_U_Item', RubyObject)

class L_U_Item(_base_L_U_Item):
    WORD = RubyString('レベルアップ効果')
    DEAD = False
    LVNB = False
    LVIB = False
L_U_Item = _reopen_class(L_U_Item, _base_L_U_Item)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    item_test_lui = locals().get('item_test') or getattr(_base_Game_Battler, 'item_test', None)

    def item_test(self, user, item):
        data = self.item_test_lui(user, item)
        if not _ruby_truthy(self.lui_check(item)):
            return data
        return True
    item_effect_test_lui = locals().get('item_effect_test') or getattr(_base_Game_Battler, 'item_effect_test', None)

    def item_effect_test(self, user, item, effect):
        data = self.item_effect_test_lui(user, item, effect)
        if not _ruby_truthy(self.lui_check(item)):
            return data
        return True
    item_apply_lui = locals().get('item_apply') or getattr(_base_Game_Battler, 'item_apply', None)

    def item_apply(self, user, item):
        self.item_apply_lui(user, item)
        if not _ruby_truthy(self._result.hit_is() == True):
            return
        if _ruby_truthy(not self.actor_is()):
            return
        if _ruby_truthy(self.dead_is() and (not L_U_Item.DEAD)):
            return
        if _ruby_truthy(self.level() >= self.max_level()):
            return
        memo = item.note().scan('<#{L_U_Item::WORD}[：:](\\\\S+)>')
        memo = memo.flatten()
        if _ruby_truthy(memo != None and (not memo.empty_is())):
            if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
                self.change_level(self.level() + int(memo[0]), L_U_Item.LVIB)
            else:
                self.change_level(self.level() + int(memo[0]), L_U_Item.LVNB)
            self._result.success = True

    def lui_check(self, item):
        if _ruby_truthy(not self.actor_is()):
            return False
        if _ruby_truthy(self.dead_is() and (not L_U_Item.DEAD)):
            return False
        if _ruby_truthy(not item.note().include_is(L_U_Item.WORD)):
            return False
        if _ruby_truthy(self.level() >= self.max_level()):
            return False
        return True
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)