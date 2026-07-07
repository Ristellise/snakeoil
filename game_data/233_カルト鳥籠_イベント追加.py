# Transpiled by SnakeOil
try:
    g.imported = g.imported or Hash({})
except Exception:
    g.imported = Hash({})
_aset(g.imported, 'CanariAlternate_ExtraEvent', True)
_base_Game_CharacterBase = globals().get('Game_CharacterBase', RubyObject)

class Game_CharacterBase(_base_Game_CharacterBase):
    attr_writer('direction')
    attr_writer('pattern')
    attr_accessor('original_pattern')
Game_CharacterBase = _reopen_class(Game_CharacterBase, _base_Game_CharacterBase)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    update_characters_ExtraEvent = locals().get('update_characters') or getattr(_base_Spriteset_Map, 'update_characters', None)

    def update_characters(self):
        self.del_character()
        self.add_character()
        return self.update_characters_ExtraEvent()

    def del_character(self):

        def _block_1282(event):
            if _ruby_truthy(event):

                def _block_1283(sprite):
                    if not _ruby_truthy(sprite.character() == event):
                        raise NextFromBlock()
                    sprite.dispose()
                    raise NextFromBlock()
                return self._character_sprites.reject_bang(_block_1283)
        _RGSS.each(g.game_map.del_events(), _block_1282)
        return g.game_map.del_events().clear()

    def add_character(self):

        def _block_1284(event):
            if _ruby_truthy(event):
                return self._character_sprites.push(Sprite_Character(self._viewport1, event))
        _RGSS.each(g.game_map.add_events(), _block_1284)
        return g.game_map.add_events().clear()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)
_base_Game_Map = globals().get('Game_Map', RubyObject)

class Game_Map(_base_Game_Map):
    MapFile = RubyString('Data/Map%03d.rvdata2')
    attr_reader('add_events')
    attr_reader('del_events')
    initialize_ExtraEvent = locals().get('__init__') or getattr(_base_Game_Map, '__init__', None)

    def __init__(self):
        self.initialize_ExtraEvent()
        self._add_events = Array([])
        self._del_events = Array([])
        self._map_data_cash = Hash({})

    def update_events(self):

        def _block_1285(event):
            return event.update()
        _RGSS.each(self._events.values(), _block_1285)

        def _block_1286(event):
            return event.update()
        return _RGSS.each(self._common_events, _block_1286)

    def add_extra_event(self, x, y, event_id, map_id=None):
        if map_id is None:
            map_id = self._map_id
        extra_id = (self._events.keys().max() or 0) + 1
        data = self.get_event_data(event_id, map_id)
        data = Marshal.load(Marshal.dump(data))
        data.x = x
        data.y = y
        data.id = extra_id
        event = Game_Event(self._map_id, data)
        _aset(self._events, extra_id, event)
        self._add_events.push(event)
        self.refresh_tile_events()
        return event

    def del_event(self, event_id):
        event = self._events.delete(event_id)
        self._del_events.push(event)
        return self.refresh_tile_events()

    def get_event_data(self, event_id, map_id):
        map_data = self.get_map_data(map_id)
        return map_data.events()[event_id]

    def get_map_data(self, map_id):
        if not ((map_data := self._map_data_cash[map_id]), map_data is not None and map_data is not False)[1]:
            if _ruby_truthy(len(self._map_data_cash) > 10):
                self._map_data_cash.clear()
            map_data = load_data(sprintf(self.MapFile, map_id))
            _aset(self._map_data_cash, map_id, map_data)
        return map_data
Game_Map = _reopen_class(Game_Map, _base_Game_Map)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def add_extra_event(self, *args):
        return g.game_map.add_extra_event(*args).id()

    def add_event(self, x, y, event_id, map_id, direction=None, pattern=None):
        event = g.game_map.add_extra_event(x, y, event_id, map_id)
        if _ruby_truthy(direction):
            event.direction = direction
        if _ruby_truthy(pattern):
            event.original_pattern = event.pattern = pattern
        return event

    def del_event(self, event_id):
        return g.game_map.del_event(event_id)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
if _ruby_truthy(g.imported['CanariAlternate_Multilayer']):
    _base_Game_Map = globals().get('Game_Map', RubyObject)

    class Game_Map(_base_Game_Map):

        def update_events(self):

            def _block_1287(event):
                self._updating_event = event
                return event.update()
            _RGSS.each(self._events.values(), _block_1287)
            self.reset_updating_event()

            def _block_1288(event):
                return event.update()
            return _RGSS.each(self._common_events, _block_1288)
    Game_Map = _reopen_class(Game_Map, _base_Game_Map)