# Transpiled by SnakeOil
_base_Sprite_Picture = globals().get('Sprite_Picture', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Picture(_base_Sprite_Picture):

    def __init__(self, viewport, picture):
        super().__init__(viewport)
        self._picture = picture
        self.update()

    def dispose(self):
        if _ruby_truthy(self.bitmap()):
            self.bitmap().dispose()
        return super().dispose()

    def update(self):
        super().update()
        self.update_bitmap()
        self.update_origin()
        self.update_position()
        self.update_zoom()
        return self.update_other()

    def update_bitmap(self):
        self.bitmap = Cache.picture(self._picture.name())

    def update_origin(self):
        if _ruby_truthy(self._picture.origin() == 0):
            self.ox = 0
            self.oy = 0
        else:
            self.ox = self.bitmap().width() / 2
            self.oy = self.bitmap().height() / 2

    def update_position(self):
        self.x = self._picture.x()
        self.y = self._picture.y()
        self.z = self._picture.number()

    def update_zoom(self):
        self.zoom_x = self._picture.zoom_x() / 100.0
        self.zoom_y = self._picture.zoom_y() / 100.0

    def update_other(self):
        self.opacity = self._picture.opacity()
        self.blend_type = self._picture.blend_type()
        self.angle = self._picture.angle()
        return self.tone().set(self._picture.tone())
Sprite_Picture = _reopen_class(Sprite_Picture, _base_Sprite_Picture)