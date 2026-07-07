# Transpiled by SnakeOil
g.VXA_640x480 = True
g.VXA_O_WIDTH = 544
g.VXA_O_HEIGHT = 416
Graphics.resize_screen(640, 480)
_base_Sprite = globals().get('Sprite', RubyObject)

class Sprite(_base_Sprite):

    def vxa_640x480_zoom(self, add_w=0, add_h=0):
        self.zoom_x = (Graphics.width() + add_w) * 1.0 / self.width()
        self.zoom_y = (Graphics.height() + add_h) * 1.0 / self.height()
Sprite = _reopen_class(Sprite, _base_Sprite)
_base_Scene_Title = globals().get('Scene_Title', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Title(_base_Scene_Title):
    if _ruby_truthy(not hasattr(_base_Scene_Title, 'create_background_vga')):
        create_background_vga = locals().get('create_background') or getattr(_base_Scene_Title, 'create_background', None)

    def create_background(self):
        self.create_background_vga()
        self._sprite1.vxa_640x480_zoom()
        return self._sprite2.vxa_640x480_zoom()
Scene_Title = _reopen_class(Scene_Title, _base_Scene_Title)
_base_Scene_Gameover = globals().get('Scene_Gameover', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Gameover(_base_Scene_Gameover):
    if _ruby_truthy(not hasattr(_base_Scene_Gameover, 'create_background_vga')):
        create_background_vga = locals().get('create_background') or getattr(_base_Scene_Gameover, 'create_background', None)

    def create_background(self):
        self.create_background_vga()
        return self._sprite.vxa_640x480_zoom()
Scene_Gameover = _reopen_class(Scene_Gameover, _base_Scene_Gameover)
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):
    if _ruby_truthy(not hasattr(_base_Spriteset_Battle, 'create_battleback1_vga')):
        create_battleback1_vga = locals().get('create_battleback1') or getattr(_base_Spriteset_Battle, 'create_battleback1', None)
        create_battleback2_vga = locals().get('create_battleback2') or getattr(_base_Spriteset_Battle, 'create_battleback2', None)
        create_enemies_vga = locals().get('create_enemies') or getattr(_base_Spriteset_Battle, 'create_enemies', None)

    def create_battleback1(self):
        self.create_battleback1_vga()
        return self._back1_sprite.vxa_640x480_zoom(36, 32)

    def create_battleback2(self):
        self.create_battleback2_vga()
        return self._back2_sprite.vxa_640x480_zoom(36, 32)
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)
_base_Game_Troop = globals().get('Game_Troop', Game_Unit)

class Game_Troop(_base_Game_Troop):
    if _ruby_truthy(not hasattr(_base_Game_Troop, 'setup_vga')):
        setup_vga = locals().get('setup') or getattr(_base_Game_Troop, 'setup', None)

    def setup(self, troop_id):
        self.setup_vga(troop_id)

        def _block_1116(enemy):
            enemy.screen_x = int(enemy.screen_x() * (Graphics.width() * 1.0 / g.VXA_O_WIDTH))
            enemy.screen_y = int(enemy.screen_y() * (Graphics.height() * 1.0 / g.VXA_O_HEIGHT))
        return _RGSS.each(self._enemies, _block_1116)
Game_Troop = _reopen_class(Game_Troop, _base_Game_Troop)
_base_Window_Base = globals().get('Window_Base', globals().get('Window', _RGSS.Window))

class Window_Base(_base_Window_Base):
    if _ruby_truthy(not hasattr(_base_Window_Base, 'draw_actor_name_vga')):
        draw_actor_name_vga = locals().get('draw_actor_name') or getattr(_base_Window_Base, 'draw_actor_name', None)
        draw_actor_class_vga = locals().get('draw_actor_class') or getattr(_base_Window_Base, 'draw_actor_class', None)
        draw_actor_hp_vga = locals().get('draw_actor_hp') or getattr(_base_Window_Base, 'draw_actor_hp', None)
        draw_actor_mp_vga = locals().get('draw_actor_mp') or getattr(_base_Window_Base, 'draw_actor_mp', None)
        draw_actor_tp_vga = locals().get('draw_actor_tp') or getattr(_base_Window_Base, 'draw_actor_tp', None)
        draw_item_name_vga = locals().get('draw_item_name') or getattr(_base_Window_Base, 'draw_item_name', None)

    def draw_actor_name(self, actor, x, y, width=144):
        return self.draw_actor_name_vga(actor, x, y, width)

    def draw_actor_class(self, actor, x, y, width=144):
        return self.draw_actor_class_vga(actor, x, y, width)

    def draw_actor_hp(self, actor, x, y, width=188):
        return self.draw_actor_hp_vga(actor, x, y, width)

    def draw_actor_mp(self, actor, x, y, width=188):
        return self.draw_actor_mp_vga(actor, x, y, width)

    def draw_actor_tp(self, actor, x, y, width=188):
        return self.draw_actor_tp_vga(actor, x, y, width)

    def draw_actor_simple_status(self, actor, x, y):
        self.draw_actor_name(actor, x, y)
        self.draw_actor_level(actor, x, y + self.line_height() * 1)
        self.draw_actor_icons(actor, x, y + self.line_height() * 2)
        self.draw_actor_class(actor, x + 152, y)
        self.draw_actor_hp(actor, x + 152, y + self.line_height() * 1)
        return self.draw_actor_mp(actor, x + 152, y + self.line_height() * 2)

    def draw_actor_param(self, actor, x, y, param_id):
        self.change_color(self.system_color())
        self.draw_text(x, y, 152, self.line_height(), Vocab.param(param_id))
        self.change_color(self.normal_color())
        return self.draw_text(x + 152, y, 36, self.line_height(), actor.param(param_id), 2)

    def draw_item_name(self, item, x, y, enabled=True, width=236):
        return self.draw_item_name_vga(item, x, y, enabled, width)
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_Window_Status = globals().get('Window_Status', Window_Selectable)

class Window_Status(_base_Window_Status):

    def draw_block1(self, y):
        self.draw_actor_name(self._actor, 4, y)
        self.draw_actor_class(self._actor, 128, y)
        return self.draw_actor_nickname(self._actor, 336, y)

    def draw_block2(self, y):
        self.draw_actor_face(self._actor, 8, y)
        self.draw_basic_info(136, y)
        return self.draw_exp_info(336, y)

    def draw_block3(self, y):
        self.draw_parameters(32, y)
        return self.draw_equipments(336, y)

    def draw_exp_info(self, x, y):
        s1 = RubyString('-------') if _ruby_truthy(self._actor.max_level_is()) else self._actor.exp()
        s2 = RubyString('-------') if _ruby_truthy(self._actor.max_level_is()) else self._actor.next_level_exp() - self._actor.exp()
        s_next = sprintf(Vocab.ExpNext, Vocab.level())
        self.change_color(self.system_color())
        self.draw_text(x, y + self.line_height() * 0, 180, self.line_height(), Vocab.ExpTotal)
        self.draw_text(x, y + self.line_height() * 2, 180, self.line_height(), s_next)
        self.change_color(self.normal_color())
        self.draw_text(x, y + self.line_height() * 1, 180, self.line_height(), s1, 2)
        return self.draw_text(x, y + self.line_height() * 3, 180, self.line_height(), s2, 2)
Window_Status = _reopen_class(Window_Status, _base_Window_Status)
_base_Window_BattleStatus = globals().get('Window_BattleStatus', Window_Selectable)

class Window_BattleStatus(_base_Window_BattleStatus):

    def gauge_area_width(self):
        return 284

    def draw_gauge_area_with_tp(self, rect, actor):
        self.draw_actor_hp(actor, rect.x() + 0, rect.y(), 136)
        self.draw_actor_mp(actor, rect.x() + 146, rect.y(), 64)
        return self.draw_actor_tp(actor, rect.x() + 220, rect.y(), 64)

    def draw_gauge_area_without_tp(self, rect, actor):
        self.draw_actor_hp(actor, rect.x() + 0, rect.y(), 166)
        return self.draw_actor_mp(actor, rect.x() + 176, rect.y(), 108)
Window_BattleStatus = _reopen_class(Window_BattleStatus, _base_Window_BattleStatus)