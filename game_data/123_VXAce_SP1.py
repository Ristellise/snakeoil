# Transpiled by SnakeOil
_base_Game_Battler = globals().get('Game_Battler', RubyObject)

class Game_Battler(_base_Game_Battler):
    attr_accessor('magic_reflection')
    vxace_sp1_opposite_is = locals().get('opposite_is') or getattr(_base_Game_Battler, 'opposite_is', None)

    def opposite_is(self, battler):
        return self.vxace_sp1_opposite_is(battler) or battler.magic_reflection()
Game_Battler = _reopen_class(Game_Battler, _base_Game_Battler)
_base_Game_Actor = globals().get('Game_Actor', RubyObject)

class Game_Actor(_base_Game_Actor):
    vxace_sp1_release_unequippable_items = locals().get('release_unequippable_items') or getattr(_base_Game_Actor, 'release_unequippable_items', None)

    def release_unequippable_items(self, item_gain=True):

        def _block_1081():
            last_equips = self.equips().dup()
            self.vxace_sp1_release_unequippable_items(item_gain)
            if _ruby_truthy(self.equips() == last_equips):
                return
        return loop(_block_1081)

    def make_auto_battle_actions(self):

        def _block_1082(i):
            return _aset(self._actions, i, self.make_action_list().max_by())
        return _RGSS.times(len(self._actions), _block_1082)
Game_Actor = _reopen_class(Game_Actor, _base_Game_Actor)
_base_Game_Player = globals().get('Game_Player', RubyObject)

class Game_Player(_base_Game_Player):
    vxace_sp1_start_map_event = locals().get('start_map_event') or getattr(_base_Game_Player, 'start_map_event', None)

    def start_map_event(self, x, y, triggers, normal):
        if _ruby_truthy(g.game_map.interpreter().running_is()):
            return
        return self.vxace_sp1_start_map_event(x, y, triggers, normal)
Game_Player = _reopen_class(Game_Player, _base_Game_Player)
_base_Game_Picture = globals().get('Game_Picture', RubyObject)

class Game_Picture(_base_Game_Picture):
    vxace_sp1_erase = locals().get('erase') or getattr(_base_Game_Picture, 'erase', None)

    def erase(self):
        self.vxace_sp1_erase()
        self._origin = 0
Game_Picture = _reopen_class(Game_Picture, _base_Game_Picture)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    vxace_sp1_command_313 = locals().get('command_313') or getattr(_base_Game_Interpreter, 'command_313', None)

    def command_313(self):
        self.vxace_sp1_command_313()
        return g.game_party.clear_results()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Sprite_Character = globals().get('Sprite_Character', RubyObject)

class Sprite_Character(_base_Sprite_Character):
    vxace_sp1_update_position = locals().get('update_position') or getattr(_base_Sprite_Character, 'update_position', None)

    def update_position(self):
        self.move_animation(self._character.screen_x() - self.x(), self._character.screen_y() - self.y())
        return self.vxace_sp1_update_position()

    def move_animation(self, dx, dy):
        if _ruby_truthy(self._animation and self._animation.position() != 3):
            self._ani_ox += dx
            self._ani_oy += dy

            def _block_1083(sprite):
                sprite.x += dx
                sprite.y += dy
            return _RGSS.each(self._ani_sprites, _block_1083)
Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)
_base_Sprite_Picture = globals().get('Sprite_Picture', RubyObject)

class Sprite_Picture(_base_Sprite_Picture):
    vxace_sp1_update_bitmap = locals().get('update_bitmap') or getattr(_base_Sprite_Picture, 'update_bitmap', None)

    def update_bitmap(self):
        if _ruby_truthy(self._picture.name().empty_is()):
            self.bitmap = None
        else:
            return self.vxace_sp1_update_bitmap()
Sprite_Picture = _reopen_class(Sprite_Picture, _base_Sprite_Picture)
_base_Window_Base = globals().get('Window_Base', RubyObject)

class Window_Base(_base_Window_Base):
    vxace_sp1_reset_font_settings = locals().get('reset_font_settings') or getattr(_base_Window_Base, 'reset_font_settings', None)

    def reset_font_settings(self):
        self.vxace_sp1_reset_font_settings()
        self.contents().font().bold = Font.default_bold()
        self.contents().font().italic = Font.default_italic()
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_Scene_Battle = globals().get('Scene_Battle', RubyObject)

class Scene_Battle(_base_Scene_Battle):
    vxace_sp1_invoke_magic_reflection = locals().get('invoke_magic_reflection') or getattr(_base_Scene_Battle, 'invoke_magic_reflection', None)

    def invoke_magic_reflection(self, target, item):
        self._subject.magic_reflection = True
        self.vxace_sp1_invoke_magic_reflection(target, item)
        self._subject.magic_reflection = False
Scene_Battle = _reopen_class(Scene_Battle, _base_Scene_Battle)