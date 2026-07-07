# Transpiled by SnakeOil
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):

    def __init__(self):
        self.create_viewports()
        self.create_tilemap()
        self.create_parallax()
        self.create_characters()
        self.create_shadow()
        self.create_weather()
        self.create_pictures()
        self.create_timer()
        self.update()

    def create_viewports(self):
        self._viewport1 = Viewport()
        self._viewport2 = Viewport()
        self._viewport3 = Viewport()
        self._viewport2.z = 50
        self._viewport3.z = 100

    def create_tilemap(self):
        self._tilemap = Tilemap(self._viewport1)
        self._tilemap.map_data = g.game_map.data()
        return self.load_tileset()

    def load_tileset(self):
        self._tileset = g.game_map.tileset()

        def _block_1010(name, i):
            return _aset(self._tilemap.bitmaps(), i, Cache.tileset(name))
        self._tileset.tileset_names().each_with_index(_block_1010)
        self._tilemap.flags = self._tileset.flags()

    def create_parallax(self):
        self._parallax = Plane(self._viewport1)
        self._parallax.z = -100

    def create_characters(self):
        self._character_sprites = Array([])

        def _block_1011(event):
            return self._character_sprites.push(Sprite_Character(self._viewport1, event))
        _RGSS.each(g.game_map.events().values(), _block_1011)

        def _block_1012(vehicle):
            return self._character_sprites.push(Sprite_Character(self._viewport1, vehicle))
        _RGSS.each(g.game_map.vehicles(), _block_1012)

        def _block_1013(follower):
            return self._character_sprites.push(Sprite_Character(self._viewport1, follower))
        g.game_player.followers().reverse_each(_block_1013)
        self._character_sprites.push(Sprite_Character(self._viewport1, g.game_player))
        self._map_id = g.game_map.map_id()

    def create_shadow(self):
        self._shadow_sprite = Sprite(self._viewport1)
        self._shadow_sprite.bitmap = Cache.system(RubyString('Shadow'))
        self._shadow_sprite.ox = self._shadow_sprite.bitmap().width() / 2
        self._shadow_sprite.oy = self._shadow_sprite.bitmap().height()
        self._shadow_sprite.z = 180

    def create_weather(self):
        self._weather = Spriteset_Weather(self._viewport2)

    def create_pictures(self):
        self._picture_sprites = Array([])

    def create_timer(self):
        self._timer_sprite = Sprite_Timer(self._viewport2)

    def dispose(self):
        self.dispose_tilemap()
        self.dispose_parallax()
        self.dispose_characters()
        self.dispose_shadow()
        self.dispose_weather()
        self.dispose_pictures()
        self.dispose_timer()
        return self.dispose_viewports()

    def dispose_tilemap(self):
        return self._tilemap.dispose()

    def dispose_parallax(self):
        if _ruby_truthy(self._parallax.bitmap()):
            self._parallax.bitmap().dispose()
        return self._parallax.dispose()

    def dispose_characters(self):

        def _block_1014(sprite):
            return sprite.dispose()
        return _RGSS.each(self._character_sprites, _block_1014)

    def dispose_shadow(self):
        return self._shadow_sprite.dispose()

    def dispose_weather(self):
        return self._weather.dispose()

    def dispose_pictures(self):

        def _block_1015(sprite):
            return sprite.dispose()
        return _RGSS.each(self._picture_sprites.compact(), _block_1015)

    def dispose_timer(self):
        return self._timer_sprite.dispose()

    def dispose_viewports(self):
        self._viewport1.dispose()
        self._viewport2.dispose()
        return self._viewport3.dispose()

    def refresh_characters(self):
        self.dispose_characters()
        return self.create_characters()

    def update(self):
        self.update_tileset()
        self.update_tilemap()
        self.update_parallax()
        self.update_characters()
        self.update_shadow()
        self.update_weather()
        self.update_pictures()
        self.update_timer()
        return self.update_viewports()

    def update_tileset(self):
        if _ruby_truthy(self._tileset != g.game_map.tileset()):
            self.load_tileset()
            return self.refresh_characters()

    def update_tilemap(self):
        self._tilemap.map_data = g.game_map.data()
        self._tilemap.ox = g.game_map.display_x() * 32
        self._tilemap.oy = g.game_map.display_y() * 32
        return self._tilemap.update()

    def update_parallax(self):
        if _ruby_truthy(self._parallax_name != g.game_map.parallax_name()):
            self._parallax_name = g.game_map.parallax_name()
            if _ruby_truthy(self._parallax.bitmap()):
                self._parallax.bitmap().dispose()
            self._parallax.bitmap = Cache.parallax(self._parallax_name)
            Graphics.frame_reset()
        self._parallax.ox = g.game_map.parallax_ox(self._parallax.bitmap())
        self._parallax.oy = g.game_map.parallax_oy(self._parallax.bitmap())

    def update_characters(self):
        if _ruby_truthy(self._map_id != g.game_map.map_id()):
            self.refresh_characters()

        def _block_1016(sprite):
            return sprite.update()
        return _RGSS.each(self._character_sprites, _block_1016)

    def update_shadow(self):
        airship = g.game_map.airship()
        self._shadow_sprite.x = airship.screen_x()
        self._shadow_sprite.y = airship.screen_y() + airship.altitude()
        self._shadow_sprite.opacity = airship.altitude() * 8
        return self._shadow_sprite.update()

    def update_weather(self):
        self._weather.type = g.game_map.screen().weather_type()
        self._weather.power = g.game_map.screen().weather_power()
        self._weather.ox = g.game_map.display_x() * 32
        self._weather.oy = g.game_map.display_y() * 32
        return self._weather.update()

    def update_pictures(self):

        def _block_1017(pic):
            try:
                self._picture_sprites[pic.number()] = self._picture_sprites[pic.number()] or Sprite_Picture(self._viewport2, pic)
            except Exception:
                self._picture_sprites[pic.number()] = Sprite_Picture(self._viewport2, pic)
            return self._picture_sprites[pic.number()].update()
        return _RGSS.each(g.game_map.screen().pictures(), _block_1017)

    def update_timer(self):
        return self._timer_sprite.update()

    def update_viewports(self):
        self._viewport1.tone().set(g.game_map.screen().tone())
        self._viewport1.ox = g.game_map.screen().shake()
        self._viewport2.color().set(g.game_map.screen().flash_color())
        self._viewport3.color().set(0, 0, 0, 255 - g.game_map.screen().brightness())
        self._viewport1.update()
        self._viewport2.update()
        return self._viewport3.update()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)