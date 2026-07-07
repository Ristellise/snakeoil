# Transpiled by SnakeOil
_base_AFT_CNT = globals().get('AFT_CNT', RubyObject)

class AFT_CNT(_base_AFT_CNT):
    WORD = RubyString('行動後反撃率')
    S_ID = 24
    PS_AV = True
    SUBST = True
    SOUND = Array([RubyString('Flash1'), 100, 150])
    TEXT = RubyString('%sのカウンター！')
AFT_CNT = _reopen_class(AFT_CNT, _base_AFT_CNT)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):

    def aftcnt_feature_objects(self):
        return self.feature_objects()
    attack_skill_id_sid_change = locals().get('attack_skill_id') or getattr(_base_Game_BattlerBase, 'attack_skill_id', None)

    def attack_skill_id(self):
        if _ruby_truthy(isinstance(SceneManager.scene(), Scene_Battle) and g.game_troop.display_after_counter2()):
            return AFT_CNT.S_ID
        return self.attack_skill_id_sid_change()
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def item_cnt_after(self, user, item):
        if not _ruby_truthy(self.movable_is()):
            return 0
        if not _ruby_truthy(item.physical_is()):
            return 0
        if not _ruby_truthy(self.opposite_is(user)):
            return 0
        return self.cnt_aft(user, item)

    def cnt_aft(self, user, item):

        def _block_1598(r, f):
            r += self.eval(f.cnt_aft())
        return self.aftcnt_feature_objects().inject(0, _block_1598)
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Game_Actor = globals().get('Game_Actor', Game_Battler)

class Game_Actor(_base_Game_Actor):

    def aftcnt_feature_objects(self):
        AFT_CNT.PS_AV
        super().aftcnt_feature_objects() + self.skills()
        return super().aftcnt_feature_objects()
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):
    invoke_item_aftercnt = locals().get('invoke_item') or getattr(_base_Scene_Battle, 'invoke_item', None)

    def invoke_item(self, target, item):
        self.invoke_item_aftercnt(target, item)
        if _ruby_truthy(AFT_CNT.SUBST):
            return
        return self.invoke_after_counter_attack(target, item)
    apply_item_effects_aftercnt = locals().get('apply_item_effects') or getattr(_base_Scene_Battle, 'apply_item_effects', None)

    def apply_item_effects(self, target, item):
        self.apply_item_effects_aftercnt(target, item)
        if not _ruby_truthy(AFT_CNT.SUBST):
            return
        return self.invoke_after_counter_attack(target, item)

    def invoke_after_counter_attack(self, target, item):
        if _ruby_truthy(rand(100) < target.item_cnt_after(self._subject, item)):
            g.game_troop.display_after_counter1 = True
            g.game_troop.display_after_counter2 = True
            self.invoke_counter_attack(target, item)
            g.game_troop.display_after_counter2 = False
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Game_Troop = globals().get('Game_Troop', Game_Unit)

class Game_Troop(_base_Game_Troop):
    attr_accessor('display_after_counter1')
    attr_accessor('display_after_counter2')
    clear_aftcnt = locals().get('clear') or getattr(_base_Game_Troop, 'clear', None)

    def clear(self):
        self.clear_aftcnt()
        self._display_after_counter1 = False
        self._display_after_counter2 = False
Game_Troop = _reopen_class(Game_Troop, _base_Game_Troop)
_base_Window_BattleLog = globals().get('Window_BattleLog', Window_Selectable)

class Window_BattleLog(_base_Window_BattleLog):
    display_counter_after = locals().get('display_counter') or getattr(_base_Window_BattleLog, 'display_counter', None)

    def display_counter(self, target, item):
        if _ruby_truthy(not g.game_troop.display_after_counter1()):
            self.display_counter_after(target, item)
        else:
            RPG.SE(AFT_CNT.SOUND[0], AFT_CNT.SOUND[1], AFT_CNT.SOUND[2]).play()
            self.add_text(sprintf(AFT_CNT.TEXT, target.name()))
            self.wait()
            self.back_one()
        g.game_troop.display_after_counter1 = False
Window_BattleLog = _reopen_class(Window_BattleLog, _base_Window_BattleLog)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def cnt_aft(self):
        if _ruby_truthy(self._cnt_aft != None):
            return self._cnt_aft
        memo = self.note().scan('<#{AFT_CNT::WORD}[：:](\\\\S+)>').flatten()
        self._cnt_aft = memo[0] if _ruby_truthy(memo != None and (not memo.empty_is())) else RubyString('0')
        return self._cnt_aft
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)