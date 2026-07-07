# Transpiled by SnakeOil
try:
    g.imported = g.imported or Hash({})
except Exception:
    g.imported = Hash({})
_aset(g.imported, 'CanariAlternate_RangeEvent', True)
_base_CaltRangeEvent = globals().get('CaltRangeEvent', RubyObject)

class CaltRangeEvent(_base_CaltRangeEvent):
    EVENT_NOTE = '\\\\[\\\\s*接触範囲\\\\s*\\\\:\\\\s*(.+?)\\\\s*\\\\]'
    WHOLE_NOTE = '\\\\<\\\\s*接触範囲\\\\s*\\\\:\\\\s*(.+?)\\\\s*\\\\>'
    RANGE_DIAGRAM = Hash({})
    _aset(RANGE_DIAGRAM, RubyString('1'), RubyString('□■□\r\n   ■★■\r\n   □■□'))
    _aset(RANGE_DIAGRAM, RubyString('2'), RubyString('□□■□□\r\n   □■■■□\r\n   ■■★■■\r\n   □■■■□\r\n   □□■□□'))
    _aset(RANGE_DIAGRAM, RubyString('3'), RubyString('□□□■□□□\r\n   □□■■■□□\r\n   □■■■■■□\r\n   ■■■★■■■\r\n   □■■■■■□\r\n   □□■■■□□\r\n   □□□■□□□'))
    _aset(RANGE_DIAGRAM, RubyString('4'), RubyString('□□□□■□□□□\r\n   □□□■■■□□□\r\n   □□■■■■■□□\r\n   □■■■■■■■□\r\n   ■■■■★■■■■\r\n   □■■■■■■■□\r\n   □□■■■■■□□\r\n   □□□■■■□□□\r\n   □□□□■□□□□'))
    _aset(RANGE_DIAGRAM, RubyString('5'), RubyString('□□□□□■□□□□□\r\n   □□□□■■■□□□□\r\n   □□□■■■■■□□□\r\n   □□■■■■■■■□□\r\n   □■■■■■■■■■□\r\n   ■■■■■★■■■■■\r\n   □■■■■■■■■■□\r\n   □□■■■■■■■□□\r\n   □□□■■■■■□□□\r\n   □□□□■■■□□□□\r\n   □□□□□■□□□□□'))
    _aset(RANGE_DIAGRAM, RubyString('前方4'), RubyString('■■■■■■■■■\r\n   □■■■■■■■□\r\n   □□■■■■■□□\r\n   □□□■■■□□□\r\n   □□□□▲□□□□'))
    _aset(RANGE_DIAGRAM, RubyString('前方5'), RubyString('■■■■■■■■■■■\r\n   □■■■■■■■■■□\r\n   □□■■■■■■■□□\r\n   □□□■■■■■□□□\r\n   □□□□■■■□□□□\r\n   □□□□□▲□□□□□'))
    RANGE_DIAGRAM[RubyString('全方向を別々に定義')] = diagrams = Array(10, RubyString('★'))
    _aset(diagrams, 2, RubyString('□■□\r\n   ■★■\r\n   □□□'))
    _aset(diagrams, 4, RubyString('□■□\r\n   ■★□\r\n   □□□'))
    _aset(diagrams, 6, RubyString('□■□\r\n   ■★■\r\n   ■□□'))
    _aset(diagrams, 8, RubyString('□□□\r\n   ■★■\r\n   □□□'))
CaltRangeEvent = _reopen_class(CaltRangeEvent, _base_CaltRangeEvent)
_base_CaltRangeEvent = globals().get('CaltRangeEvent', RubyObject)

class CaltRangeEvent(_base_CaltRangeEvent):

    @_classmethod
    def read_diagram(self, diagram):
        range_list = Array([])
        diagram = diagram.clone()
        length = diagram.index('★|▲') + 1
        last_line = None
        oy = -1

        def _block_1289(line):
            last_line = line
            oy += 1
        diagram[0, length].each_line(_block_1289)
        ox = len(last_line.scan('■|□|★|▲')) - 1
        x = ox
        y = oy
        while not _ruby_truthy(diagram.empty_is()):
            if diagram.slice_bang(0, 1) == RubyString(''):
                x = ox
                y -= 1
            elif diagram.slice_bang(0, 1) == RubyString('■'):
                range_list.push(Array([x, y]))
                x -= 1
            elif diagram.slice_bang(0, 1) == RubyString('□'):
                x -= 1
            elif diagram.slice_bang(0, 1) == RubyString('★'):
                fix = True
                x -= 1
            elif diagram.slice_bang(0, 1) == RubyString('▲'):
                fix = False
                x -= 1
        return (range_list, fix)

    @_classmethod
    def create_range(self, diagram):
        if _ruby_truthy(isinstance(diagram, String)):
            range_list, fix = self.read_diagram(diagram)
            if _ruby_truthy(fix):
                range_hash = Hash({})

                def _block_1290(key):
                    return _aset(range_hash, key, True)
                _RGSS.each(range_list, _block_1290)
                return Array(10, range_hash)
            else:
                result = Array(10, Hash({}))
                range_hash = Hash({})

                def _block_1291(key):
                    return _aset(range_hash, Array([-key[0], -key[1]]), True)
                _RGSS.each(range_list, _block_1291)
                _aset(result, 2, range_hash)
                range_hash = Hash({})

                def _block_1292(key):
                    return _aset(range_hash, Array([-key[1], -key[0]]), True)
                _RGSS.each(range_list, _block_1292)
                _aset(result, 4, range_hash)
                range_hash = Hash({})

                def _block_1293(key):
                    return _aset(range_hash, Array([-key[1], key[0]]), True)
                _RGSS.each(range_list, _block_1293)
                _aset(result, 6, range_hash)
                range_hash = Hash({})

                def _block_1294(key):
                    return _aset(range_hash, key, True)
                _RGSS.each(range_list, _block_1294)
                _aset(result, 8, range_hash)
                return result
        else:
            return Array(10)
    RANGE = Hash({})

    def _block_1295(key, diagram, create_range=locals().get('create_range'), RANGE=locals().get('RANGE'), read_diagram=locals().get('read_diagram')):
        return _aset(RANGE, key, create_range(diagram))
    _RGSS.each(_base_CaltRangeEvent.RANGE_DIAGRAM, _block_1295)
CaltRangeEvent = _reopen_class(CaltRangeEvent, _base_CaltRangeEvent)
_base_Game_Map = globals().get('Game_Map', RubyObject)

class Game_Map(_base_Game_Map):
    attr_accessor('normal_event_range_mode')
    __RangeEvent__initialize = locals().get('__init__') or getattr(_base_Game_Map, '__init__', None)

    def __init__(self):
        self.__RangeEvent__initialize()
        self._normal_event_range_mode = False
Game_Map = _reopen_class(Game_Map, _base_Game_Map)
_base_Game_Player = globals().get('Game_Player', Game_Character)

class Game_Player(_base_Game_Player):
    __RangeEvent__check_event_trigger_here = locals().get('check_event_trigger_here') or getattr(_base_Game_Player, 'check_event_trigger_here', None)

    def check_event_trigger_here(self, triggers):
        g.game_map.normal_event_range_mode = True
        self.start_map_event(self._x, self._y, triggers, True)
        g.game_map.normal_event_range_mode = False
        return self.__RangeEvent__check_event_trigger_here(triggers)
Game_Player = _reopen_class(Game_Player, _base_Game_Player)
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):
    __RangeEvent__init_private_members = locals().get('init_private_members') or getattr(_base_Game_Event, 'init_private_members', None)

    def init_private_members(self):
        self.__RangeEvent__init_private_members()
        self._range_list = None
    __RangeEvent__pos_is = locals().get('pos_is') or getattr(_base_Game_Event, 'pos_is', None)

    def pos_is(self, x, y):
        if _ruby_truthy(g.game_map.normal_event_range_mode()):
            return self.in_event_range_is(x, y, True)
        return self.__RangeEvent__pos_is(x, y) or self.in_event_range_is(x, y, False)
    __RangeEvent__setup_note_settings = locals().get('setup_note_settings') or getattr(_base_Game_Event, 'setup_note_settings', None)

    def setup_note_settings(self):
        self.__RangeEvent__setup_note_settings()
        self._range_list = self.get_range_list()

    def get_range_list(self):
        result = None
        if _ruby_truthy(self._page.event_note()[CaltRangeEvent.EVENT_NOTE]):
            result = CaltRangeEvent.RANGE[g.group_1]
            if not _ruby_truthy(result):
                result = CaltRangeEvent.create_range(g.group_1)
        elif _ruby_truthy(self._event.pages()[0].event_note()[CaltRangeEvent.WHOLE_NOTE]):
            result = CaltRangeEvent.RANGE[g.group_1]
            if not _ruby_truthy(result):
                result = CaltRangeEvent.create_range(g.group_1)
        elif True:
            pass
        return result

    def in_event_range_is(self, x, y, normal):
        if not _ruby_truthy(self._range_list):
            return False
        if not _ruby_truthy(self.normal_priority_is() == normal):
            return False
        return self._range_list[self._direction][Array([self.distance_x_from(x), self.distance_y_from(y)])]
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
if _ruby_truthy(g.imported['CanariAlternate_EventEveryone']):
    _base_Game_Player = globals().get('Game_Player', Game_Character)

    class Game_Player(_base_Game_Player):
        __RangeEvent__pos_is = locals().get('pos_is') or getattr(_base_Game_Player, 'pos_is', None)

        def pos_is(self, x, y):
            if _ruby_truthy(g.game_map.normal_event_range_mode()):
                return self.in_event_range_is(x, y, True)
            return self.__RangeEvent__pos_is(x, y) or self.in_event_range_is(x, y, False)

        def in_event_range_is(self, x, y, normal):
            if not ((event_list := self.get_list()), event_list is not None and event_list is not False)[1]:
                return False
            event_note = Calt.Read_EventNote(event_list)
            range_list = None
            if _ruby_truthy(event_note[CaltRangeEvent.EVENT_NOTE]):
                range_list = CaltRangeEvent.RANGE[g.group_1]
                if not _ruby_truthy(range_list):
                    range_list = CaltRangeEvent.create_range(g.group_1)
            elif _ruby_truthy(event_note[CaltRangeEvent.WHOLE_NOTE]):
                range_list = CaltRangeEvent.RANGE[g.group_1]
                if not _ruby_truthy(range_list):
                    range_list = CaltRangeEvent.create_range(g.group_1)
            elif True:
                pass
            if not _ruby_truthy(range_list):
                return False
            if not _ruby_truthy(self.normal_priority_is() == normal):
                return False
            return range_list[self._direction][Array([self.distance_x_from(x), self.distance_y_from(y)])]
    Game_Player = _reopen_class(Game_Player, _base_Game_Player)
    _base_Game_Event = globals().get('Game_Event', Game_Character)

    class Game_Event(_base_Game_Event):
        __RangeEvent__check_event_trigger_here = locals().get('check_event_trigger_here') or getattr(_base_Game_Event, 'check_event_trigger_here', None)

        def check_event_trigger_here(self, triggers):
            g.game_map.normal_event_range_mode = True
            self.start_map_event(self._x, self._y, triggers, True)
            g.game_map.normal_event_range_mode = False
            return self.__RangeEvent__check_event_trigger_here(triggers)
    Game_Event = _reopen_class(Game_Event, _base_Game_Event)