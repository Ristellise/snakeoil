# Transpiled by SnakeOil
_base_Game_Action = globals().get('Game_Action', RubyObject)

class Game_Action(_base_Game_Action):
    mahi_valid_is = locals().get('valid_is') or getattr(_base_Game_Action, 'valid_is', None)

    def valid_is(self):
        return self.mahi_valid_is() and self.subject().movable_mahi_is()
Game_Action = _reopen_class(Game_Action, _base_Game_Action)
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):

    def movable_mahi_is(self):
        effect_depth = None

        def _block_1606(state):
            if _ruby_truthy(state.note().include_is(RubyString('麻痺効果深度'))):
                effect_depth = state.note()
        self.states().find(_block_1606)
        if _ruby_truthy(effect_depth != None):
            effect_prob = int(g.group_1) if _ruby_truthy(RE_MATCH('<麻痺効果深度\\\\s*(\\\\d+)>', effect_depth)) else 0
            if _ruby_truthy(rand(100) < effect_prob):
                g.mahi_resist = False
                return False
        g.mahi_resist = True
        return True
    mahi_most_important_state_text = locals().get('most_important_state_text') or getattr(_base_Game_BattlerBase, 'most_important_state_text', None)

    def most_important_state_text(self):
        if _ruby_truthy(g.mahi_resist):

            def _block_1607(state):
                if not _ruby_truthy(state.message3().empty_is() or state.note().include_is(RubyString('麻痺効果深度'))):
                    return state.message3()
            _RGSS.each(self.states(), _block_1607)
            return RubyString('')
        else:
            return self.mahi_most_important_state_text()
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)