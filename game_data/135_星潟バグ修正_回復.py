# Transpiled by SnakeOil
_base_D_V_HEAL = globals().get('D_V_HEAL', RubyObject)

class D_V_HEAL(_base_D_V_HEAL):
    WORD = RubyString('[戦闘不能無視]')
D_V_HEAL = _reopen_class(D_V_HEAL, _base_D_V_HEAL)
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):

    def targets_for_friends(self):
        if _ruby_truthy(self.item().for_user_is()):
            return self.subject()
        elif _ruby_truthy(self.item().for_dead_friend_is()):
            if _ruby_truthy(self.item().for_one_is()):
                if _ruby_truthy(self._target_index < 0):
                    return self.friends_unit().random_dead_target()
                else:
                    return self.friends_unit().smooth_dead_target(self._target_index)
            else:
                return self.friends_unit().dead_members()
        elif _ruby_truthy(self.item().for_friend_is()):
            if _ruby_truthy(self.item().note().include_is(D_V_HEAL.WORD)):
                if _ruby_truthy(self.item().for_one_is()):
                    if _ruby_truthy(self._target_index < 0):
                        return self.friends_unit().random_target_void_all()
                    else:
                        return self.friends_unit().smooth_target_void_all(self._target_index)
                else:
                    return self.friends_unit().exist_members()
            elif _ruby_truthy(self.item().for_one_is()):
                if _ruby_truthy(self._target_index < 0):
                    return self.friends_unit().random_target()
                else:
                    return self.friends_unit().smooth_target(self._target_index)
            else:
                return self.friends_unit().alive_members()
        elif True:
            pass
    item_target_candidates_void_all = locals().get('item_target_candidates') or getattr(_base_Game_Action, 'item_target_candidates', None)

    def item_target_candidates(self):
        if _ruby_truthy(self.item().note().include_is(D_V_HEAL.WORD)):
            if _ruby_truthy(self.item().for_opponent_is()):
                return self.opponents_unit().exist_members()
            else:
                return self.friends_unit().exist_members()
        else:
            return self.item_target_candidates_void_all()
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
_base_Game_Unit = globals().get('Game_Unit', RubyObject)

class Game_Unit(_base_Game_Unit):

    def smooth_target_void_all(self, index):
        member = self.members()[index]

    def random_target_void_all(self):
        self.exist_members().empty_is()
        return self.exist_members()[rand(len(self.exist_members()))]

    def exist_members(self):

        def _block_1105(member):
            return member.exist_is()
        return self.members().select(_block_1105)
Game_Unit = _reopen_class(Game_Unit, _base_Game_Unit)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    item_test_void_all = locals().get('item_test') or getattr(_base_Game_Battler, 'item_test', None)

    def item_test(self, user, item):
        if _ruby_truthy(item.note().include_is(D_V_HEAL.WORD)):
            if _ruby_truthy(g.game_party.in_battle()):
                return True
            if _ruby_truthy(item.for_opponent_is()):
                return True
            if _ruby_truthy((item.damage().recover_is() and item.damage().to_hp_is()) and self.hp() < self.mhp()):
                return True
            if _ruby_truthy((item.damage().recover_is() and item.damage().to_mp_is()) and self.mp() < self.mmp()):
                return True
            if _ruby_truthy(self.item_has_any_valid_effects_is(user, item)):
                return True
            return False
        else:
            return self.item_test_void_all(user, item)
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)