# Transpiled by SnakeOil
_base_TMNPOP = globals().get('TMNPOP', RubyObject)

class TMNPOP(_base_TMNPOP):
    FONT_SIZE = 14
    FONT_OUT_ALPHA = 255
TMNPOP = _reopen_class(TMNPOP, _base_TMNPOP)
_base_Game_Character = globals().get('Game_Character', RubyObject)

class Game_Character(_base_Game_Character):
    attr_accessor('namepop')
Game_Character = _reopen_class(Game_Character, _base_Game_Character)
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):
    tmnpop_game_event_clear_page_settings = locals().get('clear_page_settings') or getattr(_base_Game_Event, 'clear_page_settings', None)

    def clear_page_settings(self):
        self.tmnpop_game_event_clear_page_settings()
        self._namepop = None
    tmnpop_game_event_setup_page_settings = locals().get('setup_page_settings') or getattr(_base_Game_Event, 'setup_page_settings', None)

    def setup_page_settings(self):
        self.tmnpop_game_event_setup_page_settings()
        self._namepop = None
        if _ruby_truthy(self._list):
            if _ruby_truthy(RE_MATCH('<namepop\\\\s*(\\\\S+?)>', self._event.name())):
                self._namepop = g.group_1

            def _block_1206(list):
                if _ruby_truthy(list.code() == 108 or list.code() == 408):
                    if _ruby_truthy(RE_MATCH('<namepop\\\\s*(\\\\S+?)>', list.parameters()[0])):
                        self._namepop = g.group_1
                else:
                    raise BreakFromBlock()
            return _RGSS.each(self._list, _block_1206)
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_Sprite_Character = globals().get('Sprite_Character', globals().get('Sprite_Base', _RGSS.Sprite_Base))

class Sprite_Character(_base_Sprite_Character):
    tmnpop_sprite_character_dispose = locals().get('dispose') or getattr(_base_Sprite_Character, 'dispose', None)

    def dispose(self):
        self.dispose_namepop()
        return self.tmnpop_sprite_character_dispose()
    tmnpop_sprite_character_update = locals().get('update') or getattr(_base_Sprite_Character, 'update', None)

    def update(self):
        self.tmnpop_sprite_character_update()
        self.update_namepop()
        if _ruby_truthy(self._character.namepop() != self._namepop):
            self._namepop = self._character.namepop()
            return self.start_namepop()

    def start_namepop(self):
        self.dispose_namepop()
        if _ruby_truthy(self._namepop == RubyString('none') or self._namepop == None):
            return
        self._namepop_sprite = Sprite(self.viewport())
        h = TMNPOP.FONT_SIZE + 4
        self._namepop_sprite.bitmap = Bitmap(h * 10, h)
        self._namepop_sprite.bitmap().font().size = TMNPOP.FONT_SIZE
        self._namepop_sprite.bitmap().font().out_color().alpha = TMNPOP.FONT_OUT_ALPHA
        self._namepop_sprite.bitmap().draw_text(0, 0, h * 10, h, self._namepop, 1)
        self._namepop_sprite.ox = h * 5
        self._namepop_sprite.oy = h
        return self.update_namepop()

    def update_namepop(self):
        if _ruby_truthy(self._namepop_sprite):
            self._namepop_sprite.x = self.x()
            self._namepop_sprite.y = self.y() - self.height()
            self._namepop_sprite.z = self.z() + 200

    def dispose_namepop(self):
        if _ruby_truthy(self._namepop_sprite):
            self._namepop_sprite.bitmap().dispose()
            self._namepop_sprite.dispose()
            self._namepop_sprite = None
Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)