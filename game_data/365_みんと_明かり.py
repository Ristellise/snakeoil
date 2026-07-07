# Transpiled by SnakeOil
_base_MINTO = globals().get('MINTO', RubyObject)

class MINTO(_base_MINTO):
    _aset(_base_MINTO.RGSS, RubyString('明かりスクリプトVXA'), True)
MINTO = _reopen_class(MINTO, _base_MINTO)
if _ruby_truthy(MINTO.RGSS[RubyString('明かりスクリプトVXA')] == True):
    _base_MINTO = globals().get('MINTO', RubyObject)

    class MINTO(_base_MINTO):

        @_classmethod
        def player_light_switch(self):
            return 999

        @_classmethod
        def player_light_variables(self):
            return 999

        @_classmethod
        def player_light_zoom_variables(self):
            return 999

        @_classmethod
        def light_set(self, belong_id):
            if belong_id == 1:
                data = Array([RubyString('stove'), 0, 6])
            elif belong_id == 2:
                data = Array([RubyString('Light_Sprite02'), -16, 2])
            else:
                data = Array([RubyString(''), 0, 1])
            return data.dup()
    MINTO = _reopen_class(MINTO, _base_MINTO)
    _base_Add_Light_Sprite = globals().get('Add_Light_Sprite', RubyObject)

    class Add_Light_Sprite(_base_Add_Light_Sprite):

        def dispose_light(self):
            if _ruby_truthy(self._light_sprite != None):
                self._light_sprite.bitmap().dispose()
                self._light_sprite.dispose()
                self._light_sprite = None

        def dispose(self):
            self.dispose_light()
            self._character.light_visible = False
            self._character.call_light = False
            self._character.dispose_data()
            return super().dispose()

        def light_set(self, id):
            self.dispose_light()
            self._light_sprite = Light_Sprite(self, id)

        def update(self):
            super().update()
            if _ruby_truthy(self._character == None):
                return
            self._character.get_light_data()
            if _ruby_truthy(self._character.light_visible() != True):
                self.dispose_light()
                return
            if _ruby_truthy(self._character.call_light() == True):
                self._character.call_light = False
                self.light_set(self._character.light_id())
            if _ruby_truthy(self._light_sprite == None):
                return
            return self._light_sprite.update()
    Add_Light_Sprite = _reopen_class(Add_Light_Sprite, _base_Add_Light_Sprite)
    _base_Add_Game_Event_Light = globals().get('Add_Game_Event_Light', RubyObject)

    class Add_Game_Event_Light(_base_Add_Game_Event_Light):

        def __init__(self):
            super().__init__()
            self._last_page_light = Hash({})

        @_classmethod
        def reset(self):
            self._last_page_light = Hash({})

        def dispose_data(self):
            if _ruby_truthy(self._last_page_light == None):
                self._last_page_light = Hash({})
                return
            return _aset(self._last_page_light, self, None)

        def get_light_data(self):
            if _ruby_truthy(isinstance(self, Game_Player)):
                if _ruby_truthy(g.game_switches[MINTO.player_light_switch()] == True):
                    if not _ruby_truthy(self.call_light()):
                        self.light_id = g.game_variables[MINTO.player_light_variables()]
                        self.light_visible = True
                        self.call_light = True
                else:
                    self.light_visible = False
                return
            if _ruby_truthy(self._last_page_light == None):
                self._last_page_light = Hash({})
            if _ruby_truthy(self._last_page_light[self] == self._page):
                if _ruby_truthy(self.light_visible() == None):
                    _aset(self._last_page_light, self, None)
                return
            self.light_visible = False
            self.call_light = False
            _aset(self._last_page_light, self, self._page)
            if _ruby_truthy(self._page != None):
                if _ruby_truthy(self._page.list() != None):

                    def _block_1614(i):
                        if _ruby_truthy(self._page.list()[i].code() == 108 or self._page.list()[i].code() == 408):

                            def _block_1615(id):
                                code = str(self._page.list()[i].parameters()[id].dup())

                                def _block_1616():
                                    pass
                                code.gsub_bang('明かり設定', _block_1616)
                                light_id = int(code)
                                if _ruby_truthy(light_id >= 1):
                                    self.light_id = light_id
                                    self.light_visible = True
                                    self.call_light = True
                                    return
                            return _RGSS.each(range(0, len(self._page.list()[i].parameters())), _block_1615)
                    return _RGSS.each(range(0, len(self._page.list())), _block_1614)

        def update(self):
            return super().update()
    Add_Game_Event_Light = _reopen_class(Add_Game_Event_Light, _base_Add_Game_Event_Light)
    _base_Light_Sprite = globals().get('Light_Sprite', globals().get('Sprite', _RGSS.Sprite))

    class Light_Sprite(_base_Light_Sprite):
        attr_accessor('name')

        def __init__(self, character, event_name):
            super().__init__()
            self._data = MINTO.light_set(event_name)
            self._name = self._data[0].dup()
            self._character = character
            self.bitmap = Cache.picture(self._name).dup()
            self._width = self.bitmap().width() / 4
            self._height = self.bitmap().height()
            self.x = self._character.x()
            self.y = self._character.y()
            self.z = 10
            self.ox = self._width / 2
            self.oy = self._height / 2
            self.visible = self._character.opacity() != 0
            self.opacity = self._character.opacity() / 2 + 32
            self.blend_type = 1
            self.zoom = self._data[2]
            self._blink_count = 0
            self.update()

        def set_data(self, name):
            self._data = MINTO.light_set(name)
            self.bitmap_dispose()
            self.bitmap = Cache.picture(self._data[0]).dup()
            self.oy = self._data[1]
            self.zoom = self._data[2]

        def set_zoom(self, n):
            self.zoom_x = n
            self.zoom_y = n

        def bitmap_dispose(self):
            if not _ruby_truthy(self.bitmap() is None):
                self.bitmap().dispose()
                self.bitmap = None

        def dispose(self):
            self.bitmap_dispose()
            return super().dispose()

        def update(self):
            super().update()
            self.x = self._character.character().screen_x()
            self.y = self._character.character().screen_y() + self._data[1]
            if _ruby_truthy(isinstance(self._character.character(), Game_Player)):
                self.zoom = g.game_variables[MINTO.player_light_zoom_variables()] / 100.0
            self.visible = self._character.character().opacity() != 0
            self.opacity = self._character.character().opacity() / 2 + 32
            self._blink_count = (self._blink_count + 1) % 48
            if self._blink_count in range(0, 12):
                return self.src_rect().set(self._width * 0, 0, self._width, self._height)
            elif self._blink_count in range(12, 24):
                return self.src_rect().set(self._width * 1, 0, self._width, self._height)
            elif self._blink_count in range(24, 36):
                return self.src_rect().set(self._width * 2, 0, self._width, self._height)
            else:
                return self.src_rect().set(self._width * 3, 0, self._width, self._height)
    Light_Sprite = _reopen_class(Light_Sprite, _base_Light_Sprite)
    _base_Game_Event = globals().get('Game_Event', Game_Character)

    class Game_Event(_base_Game_Event):
        include(lambda: Add_Game_Event_Light)
        attr_reader('event')
        attr_accessor('light_id')
        attr_accessor('light_visible')
        attr_accessor('call_light')
    Game_Event = _reopen_class(Game_Event, _base_Game_Event)
    _base_Game_Vehicle = globals().get('Game_Vehicle', Game_Character)

    class Game_Vehicle(_base_Game_Vehicle):
        include(lambda: Add_Game_Event_Light)
        attr_reader('event')
        attr_accessor('light_id')
        attr_accessor('light_visible')
        attr_accessor('call_light')
    Game_Vehicle = _reopen_class(Game_Vehicle, _base_Game_Vehicle)
    _base_Game_Player = globals().get('Game_Player', Game_Character)

    class Game_Player(_base_Game_Player):
        include(lambda: Add_Game_Event_Light)
        attr_reader('event')
        attr_accessor('light_id')
        attr_accessor('light_visible')
        attr_accessor('call_light')
    Game_Player = _reopen_class(Game_Player, _base_Game_Player)
    _base_Game_Follower = globals().get('Game_Follower', Game_Character)

    class Game_Follower(_base_Game_Follower):
        include(lambda: Add_Game_Event_Light)
        attr_reader('event')
        attr_accessor('light_id')
        attr_accessor('light_visible')
        attr_accessor('call_light')
    Game_Follower = _reopen_class(Game_Follower, _base_Game_Follower)
    _base_Game_Subplayer = globals().get('Game_Subplayer', Game_Character)

    class Game_Subplayer(_base_Game_Subplayer):
        include(lambda: Add_Game_Event_Light)
        attr_reader('event')
        attr_accessor('light_id')
        attr_accessor('light_visible')
        attr_accessor('call_light')
    Game_Subplayer = _reopen_class(Game_Subplayer, _base_Game_Subplayer)
    _base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

    class Game_Interpreter(_base_Game_Interpreter):
        command_201_Light_Sprite = locals().get('command_201') or getattr(_base_Game_Interpreter, 'command_201', None)

        def command_201(self):
            bool = self.command_201_Light_Sprite()
            Add_Game_Event_Light.reset()
            return bool
    Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
    _base_Sprite_Character = globals().get('Sprite_Character', globals().get('Sprite_Base', _RGSS.Sprite_Base))

    class Sprite_Character(_base_Sprite_Character):
        include(lambda: Add_Light_Sprite)
    Sprite_Character = _reopen_class(Sprite_Character, _base_Sprite_Character)