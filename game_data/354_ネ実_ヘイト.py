# Transpiled by SnakeOil
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    MAX_HATE = 20000
    attr_accessor('hat')
    enmity_initialize = locals().get('__init__') or getattr(_base_Game_BattlerBase, '__init__', None)

    def __init__(self):
        self.enmity_initialize()
        self._hat = 0

    def damashi_state_id(self):

        def _block_1609(state):
            if _ruby_truthy(state != None):
                if _ruby_truthy(state.name().include_is(RubyString('だまし討ち'))):
                    return state.id()
        return g.data_states.find(_block_1609)
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_RPG__BaseItem = globals().get('RPG__BaseItem', RubyObject)

class RPG__BaseItem(_base_RPG__BaseItem):

    def hate_down_depth(self):
        RE_MATCH('<敵対心減少量-(\\\\d+)>', self.note())
        return int(g.group_1) * 0.01

    def hate_up_depth(self):
        RE_MATCH('<敵対心上昇量-(\\\\d+)>', self.note())
        return int(g.group_1) * 0.01
RPG__BaseItem = _reopen_class(RPG__BaseItem, _base_RPG__BaseItem)
_register_scoped(['RPG', 'BaseItem'], RPG__BaseItem)
_base_RPG__UsableItem = globals().get('RPG__UsableItem', RubyObject)

class RPG__UsableItem(_base_RPG__UsableItem):

    def add_hate(self):
        RE_MATCH('<敵対心\\\\s*(\\\\S+)>', self.note())
        return int(g.group_1)

    def steal_hate(self):
        RE_MATCH('<盗む敵対心\\\\s*(\\\\d+)>', self.note())
        return int(g.group_1)
RPG__UsableItem = _reopen_class(RPG__UsableItem, _base_RPG__UsableItem)
_register_scoped(['RPG', 'UsableItem'], RPG__UsableItem)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):

    def clear_hate(self):
        self.hat = 0
    enmity_die = locals().get('die') or getattr(_base_Game_Battler, 'die', None)

    def die(self):
        self.enmity_die()
        return self.clear_hate()

    def execute_enmity(self, user, item):
        item.add_hate() < 0
        user.hat += item.add_hate()
        user.hat += item.add_hate()
        if _ruby_truthy(user.state_is(self.damashi_state_id())):
            ta_target = g.game_party.alive_members().index(user) - 1
            if _ruby_truthy(ta_target < 1):
                ta_target = 0
            g.game_party.alive_members()[ta_target].hat += abs(self._result.hp_damage())
        else:
            user.hat += abs(self._result.hp_damage()) * (1 - user.hate_up_plus())
        if _ruby_truthy(self._result.hp_damage() > 0):
            self.hat -= self._result.hp_damage() * (1 - self.hate_down_plus())
        if _ruby_truthy(item.steal_hate() > 0):
            steal_hates = self.hat() * (item.steal_hate() * 0.01)
            user.hat += steal_hates
            self.hat -= steal_hates
        if _ruby_truthy(user.hat() > MAX_HATE):
            user.hat = MAX_HATE
        if _ruby_truthy(self.hat() < 1):
            self.hat = 1
    enmity_item_user_effect = locals().get('item_user_effect') or getattr(_base_Game_Battler, 'item_user_effect', None)

    def item_user_effect(self, user, item):
        self.enmity_item_user_effect(user, item)
        return self.execute_enmity(user, item)
    enmity_on_battle_start = locals().get('on_battle_start') or getattr(_base_Game_Battler, 'on_battle_start', None)

    def on_battle_start(self):
        self.enmity_on_battle_start()
        return self.clear_hate()

    def hate_down_plus(self):

        def _block_1610(r, i):
            return r + i.hate_down_depth()
        return self.feature_objects().inject(0.0, _block_1610)

    def hate_up_plus(self):

        def _block_1611(r, i):
            return r + i.hate_up_depth()
        return self.feature_objects().inject(0.0, _block_1611)
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Game_Unit = globals().get('Game_Unit', RubyObject)

class Game_Unit(_base_Game_Unit):

    def top_hat(self):
        if _ruby_truthy(self.hat_sum() > 0):
            return self.alive_members().sort()[0]
        else:
            return self.random_target()

    def hat_sum(self):

        def _block_1612(r, member):
            return r + member.hat()
        return self.alive_members().inject(0, _block_1612)

    def random_target_true(self):
        return self.alive_members()[rand(len(self.alive_members()))]
Game_Unit = _reopen_class(Game_Unit, _base_Game_Unit)
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):

    def targets_for_opponents(self):
        if _ruby_truthy(self.item().for_random_is()):

            def _block_1613():
                return self.opponents_unit().random_target_true()
            return Array(self.item().number_of_targets(), _block_1613)
        elif _ruby_truthy(self.item().for_one_is()):
            num = 1 + (int(self.subject().atk_times_add()) if _ruby_truthy(self.attack_is()) else 0)
            if _ruby_truthy(self._target_index < 0):
                return Array([self.opponents_unit().top_hat()]) * num
            else:
                return Array([self.opponents_unit().smooth_target(self._target_index)]) * num
        else:
            return self.opponents_unit().alive_members()
Game_Action = _reopen_class(Game_Action, _base_Game_Action)