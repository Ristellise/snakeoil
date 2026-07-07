# Transpiled by SnakeOil
if _ruby_truthy(g.ed_rgss3 == None):
    g.ed_rgss3 = Hash({})
_aset(g.ed_rgss3, RubyString('ed_battle_face'), True)
_base_ED = globals().get('ED', RubyObject)

class ED(_base_ED):
    BTL_FACE_RECT_X = 0
    BTL_FACE_RECT_Y = 46
    BTL_FACE_RECT_WIDTH = 96
    BTL_FACE_RECT_HEIGHT = 24
ED = _reopen_class(ED, _base_ED)
_base_Window_Base = globals().get('Window_Base', globals().get('Window', _RGSS.Window))

class Window_Base(_base_Window_Base):

    def draw_battle_face(self, face_name, face_index, x, y, size=96):
        bitmap = Cache.face(face_name)
        rect = Rect(0, 0, 0, 0)
        rect.x = face_index % 4 * 96 + ED.BTL_FACE_RECT_X
        rect.y = face_index / 4 * 96 + ED.BTL_FACE_RECT_Y
        rect.width = ED.BTL_FACE_RECT_WIDTH
        rect.height = ED.BTL_FACE_RECT_HEIGHT
        self.contents().blt(x, y, bitmap, rect)
        return bitmap.dispose()
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_Window_BattleStatus = globals().get('Window_BattleStatus', Window_Selectable)

class Window_BattleStatus(_base_Window_BattleStatus):
    ed_battle_face_draw_basic_area = locals().get('draw_basic_area') or getattr(_base_Window_BattleStatus, 'draw_basic_area', None)

    def draw_basic_area(self, rect, actor):
        self.draw_battle_face(actor.face_name(), actor.face_index(), 104, rect.y())
        return self.ed_battle_face_draw_basic_area(rect, actor)
Window_BattleStatus = _reopen_class(Window_BattleStatus, _base_Window_BattleStatus)