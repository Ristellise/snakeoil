# Transpiled by SnakeOil
_base_W_REGULAR = globals().get('W_REGULAR', RubyObject)

class W_REGULAR(_base_W_REGULAR):
    M_USE = True
    M_SID = 29
    M_W_X = 536
    M_W_Y = 0
    B_USE = False
    B_SID = 100
    B_W_X = 400
    B_W_Y = 200
    FSIZE = 24
    WIDTH = 104
    HEIGHT = 218
    ITEM = Array([Hash({'icon_id': 189, 'name': RubyString('×'), 'afterword': RubyString(''), 'variable_id': 13, 'switch_id': 83, 'x': 0, 'y': 0, 'width': 80, 'name_c': 16}), Hash({'icon_id': 188, 'name': RubyString('×'), 'afterword': RubyString(''), 'variable_id': 14, 'switch_id': 83, 'x': 0, 'y': 24, 'width': 80, 'name_c': 16}), Hash({'icon_id': 187, 'name': RubyString('×'), 'afterword': RubyString(''), 'variable_id': 15, 'switch_id': 83, 'x': 0, 'y': 48, 'width': 80, 'name_c': 16}), Hash({'icon_id': 190, 'name': RubyString('×'), 'afterword': RubyString(''), 'variable_id': 16, 'switch_id': 83, 'x': 0, 'y': 72, 'width': 80, 'name_c': 16}), Hash({'icon_id': 186, 'name': RubyString('×'), 'afterword': RubyString(''), 'variable_id': 17, 'switch_id': 83, 'x': 0, 'y': 96, 'width': 80, 'name_c': 16}), Hash({'icon_id': 191, 'name': RubyString('×'), 'afterword': RubyString(''), 'variable_id': 18, 'switch_id': 83, 'x': 0, 'y': 120, 'width': 80, 'name_c': 16}), Hash({'icon_id': 184, 'name': RubyString('×'), 'afterword': RubyString(''), 'variable_id': 19, 'switch_id': 83, 'x': 0, 'y': 144, 'width': 80, 'name_c': 16}), Hash({'icon_id': 185, 'name': RubyString('×'), 'afterword': RubyString(''), 'variable_id': 20, 'switch_id': 83, 'x': 0, 'y': 168, 'width': 80, 'name_c': 16})])
W_REGULAR = _reopen_class(W_REGULAR, _base_W_REGULAR)
_base_Scene_Base = globals().get('Scene_Base', RubyObject)

class Scene_Base(_base_Scene_Base):

    def create_regular_window(self):
        self._regular_window = Window_Regular()
Scene_Base = _reopen_class(Scene_Base, _base_Scene_Base)
_base_Window_Regular = globals().get('Window_Regular', Window_Base)

class Window_Regular(_base_Window_Regular):

    def __init__(self):
        super().__init__(self.x(), self.y(), self.width(), self.height())
        self.contents().font().size = W_REGULAR.FSIZE
        self.z = 1
        self.draw_all_item()
        self.visible = self.visible_flag()

    def x(self):
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Map)):
            return W_REGULAR.M_W_X
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return W_REGULAR.B_W_X

    def y(self):
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Map)):
            return W_REGULAR.M_W_Y
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return W_REGULAR.B_W_Y

    def visible_flag(self):
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Map)):
            return g.game_switches[W_REGULAR.M_SID]
        if _ruby_truthy(SceneManager.scene_is_is(Scene_Battle)):
            return g.game_switches[W_REGULAR.B_SID]

    def width(self):
        return W_REGULAR.WIDTH

    def height(self):
        return W_REGULAR.HEIGHT

    def draw_all_item(self):
        self._item_variables = Array([])

        def _block_1562(item, i_data):
            rect = Rect(item['x'], item['y'], item['width'], W_REGULAR.FSIZE)
            s_id = W_REGULAR.ITEM[i_data]['switch_id']
            v_id = W_REGULAR.ITEM[i_data]['variable_id']
            self._item_variables.push(Array([g.game_switches[s_id], g.game_variables[v_id], Array([rect])]))
            return self.part_refresh(i_data, True)
        return W_REGULAR.ITEM.each_with_index(_block_1562)

    def update(self):
        super().update()
        if _ruby_truthy(self.visible() != self.visible_flag()):
            self.visible = self.visible_flag()
            return self.draw_all_item()

        def _block_1563(i_data):
            return self.part_refresh(i_data)
        return self._item_variables.each_index(_block_1563)

    def part_refresh(self, i_data, first=False):
        s_id = W_REGULAR.ITEM[i_data]['switch_id']
        v_id = W_REGULAR.ITEM[i_data]['variable_id']
        if _ruby_truthy((not first and g.game_switches[s_id] == self._item_variables[i_data][0]) and g.game_variables[v_id] == self._item_variables[i_data][1]):
            return
        rect = self._item_variables[i_data][2][0]
        self.contents().clear_rect(rect)
        if _ruby_truthy(not g.game_switches[s_id]):
            return
        _aset(self._item_variables, i_data, Array([g.game_switches[s_id], g.game_variables[v_id], Array([rect])]))
        if _ruby_truthy(W_REGULAR.ITEM[i_data]['icon_id'] != None and W_REGULAR.ITEM[i_data]['icon_id'] != 0):
            self.draw_icon(W_REGULAR.ITEM[i_data]['icon_id'], rect.x(), rect.y())
            rect2 = rect.clone()
            if _ruby_truthy(W_REGULAR.ITEM[i_data]['name'] != None and W_REGULAR.ITEM[i_data]['name'] != RubyString('')):
                rect2.x += 24
                self.contents().font().color = self.text_color(W_REGULAR.ITEM[i_data]['name_c'])
                self.draw_text(rect2, W_REGULAR.ITEM[i_data]['name'], 0)
        elif _ruby_truthy(W_REGULAR.ITEM[i_data]['name'] != None and W_REGULAR.ITEM[i_data]['name'] != RubyString('')):
            self.contents().font().color = self.text_color(W_REGULAR.ITEM[i_data]['name_c'])
            self.draw_text(rect, W_REGULAR.ITEM[i_data]['name'], 0)
        self.contents().font().color = self.normal_color()
        text = str(g.game_variables[v_id])
        if _ruby_truthy(W_REGULAR.ITEM[i_data]['afterword'] != None and W_REGULAR.ITEM[i_data]['afterword'] != RubyString('')):
            text = text + W_REGULAR.ITEM[i_data]['afterword']
        return self.draw_text(rect, text, 2)
Window_Regular = _reopen_class(Window_Regular, _base_Window_Regular)
_base_Scene_Map = globals().get('Scene_Map', globals().get('Scene_Base', _RGSS.Scene_Base))

class Scene_Map(_base_Scene_Map):
    create_all_windows_rw = locals().get('create_all_windows') or getattr(_base_Scene_Map, 'create_all_windows', None)

    def create_all_windows(self):
        self.create_all_windows_rw()
        if _ruby_truthy(W_REGULAR.M_USE):
            return self.create_regular_window()
Scene_Map = _reopen_class(Scene_Map, _base_Scene_Map)