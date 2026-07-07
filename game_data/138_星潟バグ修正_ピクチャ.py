# Transpiled by SnakeOil
_base_Sprite_Picture = globals().get('Sprite_Picture', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Picture(_base_Sprite_Picture):
    update_origin_noname = locals().get('update_origin') or getattr(_base_Sprite_Picture, 'update_origin', None)

    def update_origin(self):
        if _ruby_truthy(self._picture.name().empty_is()):
            self.ox = 0
            self.oy = 0
        else:
            return self.update_origin_noname()
Sprite_Picture = _reopen_class(Sprite_Picture, _base_Sprite_Picture)