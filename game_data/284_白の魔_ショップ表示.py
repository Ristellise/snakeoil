# Transpiled by SnakeOil
_base_WD_shopstatus_ini = globals().get('WD_shopstatus_ini', RubyObject)

class WD_shopstatus_ini(_base_WD_shopstatus_ini):
    MemberChange = False
    E_type_slot_id = Array([])
    Chara_view = True
    Face_view = True
    _aset(E_type_slot_id, 0, 0)
    _aset(E_type_slot_id, 1, 1)
    _aset(E_type_slot_id, 2, 2)
    _aset(E_type_slot_id, 3, 3)
    _aset(E_type_slot_id, 4, 4)
WD_shopstatus_ini = _reopen_class(WD_shopstatus_ini, _base_WD_shopstatus_ini)
_base_Window_ShopStatus = globals().get('Window_ShopStatus', Window_Base)

class Window_ShopStatus(_base_Window_ShopStatus):

    def draw_equip_info(self, x, y):
        self._actor = self.status_member()
        self._temp_actor = None
        return self.draw_actor_equip_info(x, y, self._actor)

    def status_member(self):
        return self.status_members()[self._page_index]

    def status_members(self):
        if _ruby_truthy(WD_shopstatus_ini.MemberChange):
            members = Array([])

            def _block_1419(actor):
                if _ruby_truthy(actor):
                    if _ruby_truthy(g.game_switches[WD_memberchange_ini.Initial_switch + actor.id() - 1]):
                        return members.push(g.game_actors[actor.id()])
            _RGSS.each(g.data_actors, _block_1419)
            return members
        else:
            return g.game_party.members()

    def page_max(self):
        return len(self.status_members())

    def draw_equip_info(self, x, y):
        self._actor = self.status_member()
        self._slot_id = None
        self._slot_id = WD_shopstatus_ini.E_type_slot_id[self._item.etype_id()]
        if _ruby_truthy(self._slot_id):
            if _ruby_truthy(self._actor):
                temp_actor = Marshal.load(Marshal.dump(self._actor))
                temp_actor.force_change_equip(self._slot_id, self._item)
                self.set_temp_actor(temp_actor)
                i = 0
                self.draw_actor_name(self._actor, 4, self.line_height() * 2)
                if _ruby_truthy(WD_shopstatus_ini.Chara_view):
                    self.draw_actor_graphic(self._actor, 140, self.line_height() * 3)
                if _ruby_truthy(WD_shopstatus_ini.Face_view):
                    self.draw_actor_face(self._actor, 4, self.line_height() * 4)

                def _block_1420(i):
                    return self.draw_item(4, self.line_height() * (3.5 + i), 2 + i)
                _RGSS.times(6, _block_1420)
            self.contents().font().size = 16
            self.change_color(self.normal_color())
            self.draw_text(x, y + 200, 200, self.line_height(), RubyString('Q W: キャラクター切り替え'), 0)
            self.contents().font().size = 24

    def set_temp_actor(self, temp_actor):
        if _ruby_truthy(self._temp_actor == temp_actor):
            return
        self._temp_actor = temp_actor

    def draw_item(self, x, y, param_id):
        self.draw_param_name(x + 4, y, param_id)
        if _ruby_truthy(self._actor):
            self.draw_current_param(x + 94, y, param_id)
        self.draw_right_arrow(x + 126, y)
        if _ruby_truthy(self._temp_actor):
            return self.draw_new_param(x + 150, y, param_id)

    def draw_param_name(self, x, y, param_id):
        self.change_color(self.system_color())
        return self.draw_text(x, y, 80, self.line_height(), Vocab.param(param_id))

    def draw_current_param(self, x, y, param_id):
        self.change_color(self.normal_color())
        return self.draw_text(x, y, 32, self.line_height(), self._actor.param(param_id), 2)

    def draw_right_arrow(self, x, y):
        self.change_color(self.system_color())
        return self.draw_text(x, y, 22, self.line_height(), RubyString('→'), 1)

    def draw_new_param(self, x, y, param_id):
        if _ruby_truthy(self._actor.equippable_is(self._item)):
            new_value = self._temp_actor.param(param_id)
            self.change_color(self.param_change_color(new_value - self._actor.param(param_id)))
        else:
            new_value = RubyString('-')
            self.change_color(self.normal_color())
        return self.draw_text(x, y, 32, self.line_height(), new_value, 2)

    def update_page(self):
        if _ruby_truthy((self.visible() and Input.repeat_is('L')) and self.page_max() > 1):
            Sound.play_cursor()
            self._page_index = (self._page_index + 1) % self.page_max()
            return self.refresh()
        elif _ruby_truthy((self.visible() and Input.repeat_is('R')) and self.page_max() > 1):
            Sound.play_cursor()
            self._page_index = (self._page_index - 1) % self.page_max()
            return self.refresh()
        elif True:
            pass
Window_ShopStatus = _reopen_class(Window_ShopStatus, _base_Window_ShopStatus)