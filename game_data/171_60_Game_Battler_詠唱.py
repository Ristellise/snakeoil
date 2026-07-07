# Transpiled by SnakeOil
ATB.ver('Game_Battler3_chant', 1.6)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    attr_reader('chant_object')
    attr_reader('chant_type')
    attr_accessor('last_choice_target_index')

    def clear_chant(self):
        if _ruby_truthy(self._chant_object):
            self.remove_state(self._chant_object.chant_state())
        self._chant_object = None
        self._chant_type = None
        self._chant_count = None
        self._max_chant_count = None
        self._chant_action_forced = False
        self._chant_target_index = None
        self._act_chant = False

    def chanting_is(self):
        return self._chant_type

    def set_chant(self, object):
        chant_param = object.chant()
        self._chant_object = object
        self._chant_type = chant_param[0]
        self._chant_count = 0
        self._max_chant_count = chant_param[1] + rand(chant_param[2] + 1)
        if _ruby_truthy(self.current_action().forcing()):
            self._chant_action_forced = True
        self._chant_target_index = self.current_action().target_index()
        return self.add_state(object.chant_state())

    def act_chant_is(self):
        if _ruby_truthy(not self.chanting_is() or self._chant_count < self._max_chant_count):
            return False
        if _ruby_truthy(BattleManager.in_turn_is()):
            self.chant_force_action()
        return True

    def chant_force_action(self):
        self.clear_actions()
        action = Game_Action(self, True if _ruby_truthy(self._chant_action_forced) else RubyString('chant'))
        if _ruby_truthy(isinstance(self._chant_object, RPG.Skill)):
            action.set_skill(self._chant_object.id())
        elif _ruby_truthy(isinstance(self._chant_object, RPG.Item)):
            action.set_item(self._chant_object.id())
        elif True:
            pass
        action.target_index = self._chant_target_index
        self._act_chant = True
        if _ruby_truthy(not self.usable_is(action.item())):
            self._act_chant = action.item().chant_not_valid_message()
            action.clear()
        return self._actions.push(action)

    def valid_is(self):
        return self.forcing() and self.item() or self.subject().usable_is(self.item())

    def ap_rate(self):
        if _ruby_truthy(self.chanting_is()):
            rate = float(self._chant_count) / self._max_chant_count
        else:
            rate = float(self._ap) / ATB.MAX_AP
        if _ruby_truthy(rate > 1):
            rate = 1.0
        return rate

    def ap_rate_100(self):
        return int(self.ap_rate() * 100)
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RubyObject)

class RPG__UsableItem(_base_RPG__UsableItem):

    def chant(self):
        return Array([int(g.group_1), int(g.group_2), int(g.group_3)]) if _ruby_truthy(RE_MATCH(self._note, '<詠唱=(\\\\d+),\\\\[(\\\\-*\\\\d+),(\\\\d+)\\\\]>')) else None

    def chant_message(self):
        return g.group_1 if _ruby_truthy(RE_MATCH(self._note, '<詠唱文=(\\\\S+?)>')) else None

    def chant_animation(self):
        return int(g.group_1) if _ruby_truthy(RE_MATCH(self._note, '<詠唱アニメ=(\\\\d+)>')) else None

    def chant_state(self):
        return int(g.group_1) if _ruby_truthy(RE_MATCH(self._note, '<詠唱ステート=(\\\\d+)>')) else 0

    def chant_not_valid_message(self):
        return g.group_1 if _ruby_truthy(RE_MATCH(self._note, '<詠唱失敗文=(\\\\S+?)>')) else RubyString('')
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):

    def usable_item_conditions_met_is(self, item):
        if _ruby_truthy(item.chant() and self.chant_sealed_is()):
            return False
        return self.movable_is() and self.occasion_ok_is(item)

    def chant_sealed_is(self):
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle) and len(self._actions) > 1):
            return True

        def _block_1161(obj):
            if _ruby_truthy(RE_MATCH(obj.note(), '<詠唱禁止>')):
                return True
        _RGSS.each(self.feature_objects(), _block_1161)
        return False
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):

    def make_targets(self):
        if _ruby_truthy(self.forcing() != True and self.subject().confusion_is()):
            return self.confusion_target()
        elif _ruby_truthy(self.item().for_opponent_is()):
            return self.targets_for_opponents()
        elif _ruby_truthy(self.item().for_friend_is()):
            return self.targets_for_friends()
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
_base_Scene_Battle = globals().get('Scene_Battle', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Battle(_base_Scene_Battle):

    def display_chant_message(self, object):
        text = object.chant_message()
        if _ruby_truthy(text):
            return self._log_window.add_text(self._chant_battler.name() + text)

    def chant_display_end_item(self):
        return self.log_wait_and_clear()
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)
_base_Window_BattleItem = globals().get('Window_BattleItem', Window_ItemList)

class Window_BattleItem(_base_Window_BattleItem):

    def enable_is(self, item):
        return BattleManager.action_battler().usable_is(item)
Window_BattleItem = _reopen_class(Window_BattleItem, _base_Window_BattleItem)