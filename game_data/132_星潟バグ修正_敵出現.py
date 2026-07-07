# Transpiled by SnakeOil
_base_Game_BattlerBase = globals().get('Game_BattlerBase', RubyObject)

class Game_BattlerBase(_base_Game_BattlerBase):
    attr_accessor('void_appear')
    initialize_hidden = locals().get('__init__') or getattr(_base_Game_BattlerBase, '__init__', None)

    def __init__(self):
        self.initialize_hidden()
        self._void_appear = False
    appear_hidden = locals().get('appear') or getattr(_base_Game_BattlerBase, 'appear', None)

    def appear(self):
        if _ruby_truthy(self._void_appear == True):
            return
        return self.appear_hidden()
Game_BattlerBase = _reopen_class(Game_BattlerBase, _base_Game_BattlerBase)
_base_Game_Battler = globals().get('Game_Battler', Game_BattlerBase)

class Game_Battler(_base_Game_Battler):
    on_battle_end_hidden = locals().get('on_battle_end') or getattr(_base_Game_Battler, 'on_battle_end', None)

    def on_battle_end(self):
        if _ruby_truthy(self.enemy_is() and self.hidden_is()):
            self.void_appear = True
        return self.on_battle_end_hidden()
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)