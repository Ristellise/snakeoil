# Transpiled by SnakeOil
_base_MOG_ACTIVE_TIMER = globals().get('MOG_ACTIVE_TIMER', RubyObject)

class MOG_ACTIVE_TIMER(_base_MOG_ACTIVE_TIMER):
    TIMER_POS = Array([130, 30])
    METER_POS = Array([60, 9])
    NUMBER_POS = Array([104, 24])
    FIRE_POS = Array([60, 0])
    METER_FLOW_SPEED = 5
    FIRE_ANIMATION_SPEED = 3
    HUD_Z = 50
MOG_ACTIVE_TIMER = _reopen_class(MOG_ACTIVE_TIMER, _base_MOG_ACTIVE_TIMER)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('timer_prev')
    mog_timer_meter_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self._timer_prev = 1
        self.mog_timer_meter_initialize()
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_Timer = globals().get('Game_Timer', RubyObject)

class Game_Timer(_base_Game_Timer):
    attr_reader('count')
Game_Timer = _reopen_class(Game_Timer, _base_Game_Timer)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):
    mog_timer_meter_command_124 = locals().get('command_124') or getattr(_base_Game_Interpreter, 'command_124', None)

    def command_124(self):
        self.mog_timer_meter_command_124()
        g.game_system.timer_prev = g.game_timer.count() - 60
        if _ruby_truthy(g.game_timer.count() <= 0):
            g.game_system.timer_prev = 1
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Sprite_Timer = globals().get('Sprite_Timer', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Timer(_base_Sprite_Timer):
    include(lambda: MOG_ACTIVE_TIMER)

    def __init__(self, viewport):
        super().__init__(viewport)
        self.dispose()
        self.update_timer()
        self.create_layout()
        self.create_meter()
        self.create_number()
        self.create_fire()
        self.update_visible()

    def create_layout(self):
        self._layout = Sprite()
        self._layout.bitmap = Cache.system(RubyString('Timer_Layout'))
        self._layout.z = self.HUD_Z
        self._layout.x = self.TIMER_POS[0]
        self._layout.y = self.TIMER_POS[1]

    def create_meter(self):
        self._meter_flow = 0
        self._meter_image = Cache.system(RubyString('Timer_Meter'))
        self._meter_bitmap = Bitmap(self._meter_image.width(), self._meter_image.height())
        self._meter_range = self._meter_image.width() / 3
        self._meter_width = self._meter_range * g.game_timer.count() / g.game_system.timer_prev()
        if _ruby_truthy(g.game_timer.count() < 0):
            self._meter_width = 0
        self._meter_height = self._meter_image.height()
        self._meter_src_rect = Rect(self._meter_range, 0, self._meter_width, self._meter_height)
        self._meter_bitmap.blt(0, 0, self._meter_image, self._meter_src_rect)
        self._meter_sprite = Sprite()
        self._meter_sprite.bitmap = self._meter_bitmap
        self._meter_sprite.z = 1 + self.HUD_Z
        self._meter_sprite.x = self.TIMER_POS[0] + self.METER_POS[0]
        self._meter_sprite.y = self.TIMER_POS[1] + self.METER_POS[1]
        return self.update_flow()

    def create_number(self):
        self._number_image = Cache.system(RubyString('Timer_Number'))
        self._number_bitmap = Bitmap(self._number_image.width(), self._number_image.height())
        self._number_sprite = Sprite()
        self._number_sprite.bitmap = self._number_bitmap
        self._number_sprite.z = 3 + self.HUD_Z
        self._number_sprite.x = self.TIMER_POS[0] + self.NUMBER_POS[0]
        self._number_sprite.y = self.TIMER_POS[1] + self.NUMBER_POS[1]
        self._number_cw = self._number_image.width() / 10
        self._number_ch = self._number_image.height()
        self.refresh_number()
        self._number = self._total_sec

    def create_fire(self):
        self._fire_flow = 0
        self._fire_flow_speed = 0
        self._fire_refresh = False
        self._fire_image = Cache.system(RubyString('Timer_Fire'))
        self._fire_bitmap = Bitmap(self._fire_image.width(), self._fire_image.height())
        self._fire_width = self._fire_image.width() / 4
        self._fire_src_rect_back = Rect(0, 0, self._fire_width, self._fire_image.height())
        self._fire_bitmap.blt(0, 0, self._fire_image, self._fire_src_rect_back)
        self._fire_sprite = Sprite()
        self._fire_sprite.bitmap = self._fire_bitmap
        self._fire_sprite.z = 2 + self.HUD_Z
        self._fire_sprite.x = -5 + self._meter_width + self.TIMER_POS[0] + self.FIRE_POS[0]
        self._fire_sprite.y = self.TIMER_POS[1] + self.FIRE_POS[1]
        return self.update_fire()

    def dispose(self):
        if _ruby_truthy(self._layout == None):
            return
        self._layout.bitmap().dispose()
        self._layout.dispose()
        self._layout = None
        self._meter_sprite.bitmap().dispose()
        self._meter_sprite.dispose()
        self._meter_bitmap.dispose()
        self._number_sprite.bitmap().dispose()
        self._number_sprite.dispose()
        self._number_bitmap.dispose()
        self._fire_bitmap.dispose()
        self._fire_sprite.bitmap().dispose()
        self._fire_sprite.dispose()
        self._number_image.dispose()
        self._meter_image.dispose()
        self._fire_image.dispose()
        return super().dispose()

    def update(self):
        super().update()
        self.update_visible()
        if _ruby_truthy(g.game_timer.working_is()):
            self.update_timer()
            self.update_flow()
            self.update_fire()
            return self.refresh_number()

    def can_visible_is(self):
        if _ruby_truthy(not g.game_timer.working_is()):
            return False
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Map) or SceneManager.scene_is_is(Scene_Battle)):
            return True
        else:
            return False
        return True

    def update_visible(self):
        self._vis = self.can_visible_is()
        self._meter_sprite.visible = self._vis
        self._number_sprite.visible = self._vis
        self._layout.visible = self._vis
        self._fire_sprite.visible = self._vis

    def draw_number(self, x, y, value):
        self._number_text = str(abs(value)).split('')
        plus_x = -self._number_cw * len(self._number_text)
        for r in range(0, len(self._number_text) - 1 + 1):
            self._number_abs = int(self._number_text[r])
            self._number_src_rect = Rect(self._number_cw * self._number_abs, 0, self._number_cw, self._number_ch)
            self._number_bitmap.blt(plus_x + x + self._number_cw * r, y, self._number_image, self._number_src_rect)

    def refresh_number(self):
        if _ruby_truthy(self._number == self._time_sec):
            return
        self._number = self._time_sec
        self._min = self._number / 60
        self._sec = self._number % 60
        self._number_sprite.bitmap().clear()
        if _ruby_truthy(self._min < 10):
            self.draw_number(self._number_cw * 1, 0, 0)
        self.draw_number(self._number_cw * 2, 0, self._min)
        if _ruby_truthy(self._sec < 10):
            self.draw_number(self._number_cw * 4, 0, 0)
        return self.draw_number(self._number_cw * 5, 0, self._sec)

    def update_timer(self):
        self._time_sec = g.game_timer.count() / 60
        self._time_flow = g.game_timer.count() - 60

    def update_flow(self):
        self._meter_sprite.bitmap().clear()
        self._meter_width = self._meter_range * self._time_flow / g.game_system.timer_prev()
        if _ruby_truthy(self._time_flow < 0):
            self._meter_width = 0
        self._meter_src_rect = Rect(self._meter_flow, 0, self._meter_width, self._meter_height)
        self._meter_bitmap.blt(0, 0, self._meter_image, self._meter_src_rect)
        self._meter_flow += self.METER_FLOW_SPEED
        if _ruby_truthy(self._meter_flow >= self._meter_image.width() - self._meter_range):
            self._meter_flow = 0

    def update_fire(self):
        self._fire_flow_speed += 1
        if _ruby_truthy(self._fire_flow_speed > self.FIRE_ANIMATION_SPEED):
            self._fire_flow += 1
            self._fire_flow_speed = 0
            if _ruby_truthy(self._fire_flow == 4):
                self._fire_flow = 0
            self._fire_refresh = True
        self._fire_sprite.x = -5 + self._meter_width + self.TIMER_POS[0] + self.FIRE_POS[0]
        if _ruby_truthy(self._fire_refresh == False):
            return
        self._fire_sprite.bitmap().clear()
        self._fire_refresh = False
        self._fire_src_rect_back = Rect(self._fire_width * self._fire_flow, 0, self._fire_width, self._fire_image.height())
        return self._fire_bitmap.blt(0, 0, self._fire_image, self._fire_src_rect_back)
Sprite_Timer = _reopen_class(Sprite_Timer, _base_Sprite_Timer)
g.mog_rgss3_active_timer = True