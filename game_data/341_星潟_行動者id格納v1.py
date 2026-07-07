# Transpiled by SnakeOil
_base_SELF_AND_TARGET = globals().get('SELF_AND_TARGET', RubyObject)

class SELF_AND_TARGET(_base_SELF_AND_TARGET):
    ALL = True
    WORD = RubyString('<変数格納>')
    SV = 227
    TV = 228
SELF_AND_TARGET = _reopen_class(SELF_AND_TARGET, _base_SELF_AND_TARGET)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    item_apply_self_and_target = locals().get('item_apply') or getattr(_base_Game_Battler, 'item_apply', None)

    def item_apply(self, user, item):
        if _ruby_truthy(SELF_AND_TARGET.ALL or item.note().include_is(SELF_AND_TARGET.WORD)):
            if _ruby_truthy(user.actor_is()):
                _aset(g.game_variables, SELF_AND_TARGET.SV, user.id())
            else:
                _aset(g.game_variables, SELF_AND_TARGET.SV, user.index() * -1)
            if _ruby_truthy(self.actor_is()):
                _aset(g.game_variables, SELF_AND_TARGET.TV, self.id())
            else:
                _aset(g.game_variables, SELF_AND_TARGET.TV, -self.index())
        return self.item_apply_self_and_target(user, item)
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)