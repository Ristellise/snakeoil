# Transpiled by SnakeOil
try:
    g.imported = g.imported or Hash({})
except Exception:
    g.imported = Hash({})
_aset(g.imported, 'CanariAlternate_EventNote', True)
_base_Calt = globals().get('Calt', RubyObject)

class Calt(_base_Calt):

    @_classmethod
    def Read_EventNote(self, list):
        if not _ruby_truthy(list and list[(i := 0)].code() == 108):
            return String()
        note = list[i].parameters()[0]
        while _ruby_truthy(Array([108, 408]).include_is(list[(i := (i + 1))].code())):
            note += RubyString(f'{list[i].parameters()[0]}')
        return note
Calt = _reopen_class(Calt, _base_Calt)
_base_Game_Event = globals().get('Game_Event', Game_Character)

class Game_Event(_base_Game_Event):
    setup_page_settings_EventNote = locals().get('setup_page_settings') or getattr(_base_Game_Event, 'setup_page_settings', None)

    def setup_page_settings(self):
        self.setup_page_settings_EventNote()
        return self.setup_note_settings()

    def setup_note_settings(self):
        pass

    def whole_note_include_is(self, keyword):
        return True if _ruby_truthy(RE_MATCH(self._event.pages()[0].event_note(), keyword)) else False

    def event_note_include_is(self, keyword):
        return True if _ruby_truthy(RE_MATCH(self._page.event_note(), keyword)) else False
Game_Event = _reopen_class(Game_Event, _base_Game_Event)
_base_RPG__Event__Page = globals().get('RPG__Event__Page', RubyObject)

class RPG__Event__Page(_base_RPG__Event__Page):
    attr_writer('event_note')

    def event_note(self):
        try:
            self._event_note = self._event_note or Calt.Read_EventNote(self._list)
        except Exception:
            self._event_note = Calt.Read_EventNote(self._list)
        return self._event_note
RPG__Event__Page = _reopen_class(RPG__Event__Page, _base_RPG__Event__Page)
_register_scoped(['RPG', 'Event', 'Page'], RPG__Event__Page)