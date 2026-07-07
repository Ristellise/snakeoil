# Transpiled by SnakeOil
_base_Spriteset_Battle = globals().get('Spriteset_Battle', RubyObject)

class Spriteset_Battle(_base_Spriteset_Battle):

    def __init__(self):
        self.create_viewports()
        self.create_battleback1()
        self.create_battleback2()
        self.create_enemies()
        self.create_actors()
        self.create_pictures()
        self.create_timer()
        self.update()

    def create_viewports(self):
        self._viewport1 = Viewport()
        self._viewport2 = Viewport()
        self._viewport3 = Viewport()
        self._viewport2.z = 50
        self._viewport3.z = 100

    def create_battleback1(self):
        self._back1_sprite = Sprite(self._viewport1)
        self._back1_sprite.bitmap = self.battleback1_bitmap()
        self._back1_sprite.z = 0
        return self.center_sprite(self._back1_sprite)

    def create_battleback2(self):
        self._back2_sprite = Sprite(self._viewport1)
        self._back2_sprite.bitmap = self.battleback2_bitmap()
        self._back2_sprite.z = 1
        return self.center_sprite(self._back2_sprite)

    def battleback1_bitmap(self):
        if _ruby_truthy(self.battleback1_name()):
            return Cache.battleback1(self.battleback1_name())
        else:
            return self.create_blurry_background_bitmap()

    def battleback2_bitmap(self):
        if _ruby_truthy(self.battleback2_name()):
            return Cache.battleback2(self.battleback2_name())
        else:
            return Bitmap(1, 1)

    def create_blurry_background_bitmap(self):
        source = SceneManager.background_bitmap()
        bitmap = Bitmap(640, 480)
        bitmap.stretch_blt(bitmap.rect(), source, source.rect())
        bitmap.radial_blur(120, 16)
        return bitmap

    def battleback1_name(self):
        if _ruby_truthy(g.BTEST):
            return g.data_system.battleback1_name()
        elif _ruby_truthy(g.game_map.battleback1_name()):
            return g.game_map.battleback1_name()
        elif _ruby_truthy(g.game_map.overworld_is()):
            return self.overworld_battleback1_name()
        elif True:
            pass

    def battleback2_name(self):
        if _ruby_truthy(g.BTEST):
            return g.data_system.battleback2_name()
        elif _ruby_truthy(g.game_map.battleback2_name()):
            return g.game_map.battleback2_name()
        elif _ruby_truthy(g.game_map.overworld_is()):
            return self.overworld_battleback2_name()
        elif True:
            pass

    def overworld_battleback1_name(self):
        g.game_player.vehicle()
        self.ship_battleback1_name()
        return self.normal_battleback1_name()

    def overworld_battleback2_name(self):
        g.game_player.vehicle()
        self.ship_battleback2_name()
        return self.normal_battleback2_name()

    def normal_battleback1_name(self):
        return (self.terrain_battleback1_name(self.autotile_type(1)) or self.terrain_battleback1_name(self.autotile_type(0))) or self.default_battleback1_name()

    def normal_battleback2_name(self):
        return (self.terrain_battleback2_name(self.autotile_type(1)) or self.terrain_battleback2_name(self.autotile_type(0))) or self.default_battleback2_name()

    def terrain_battleback1_name(self, type):
        if type == 24 or type == 25:
            pass
        elif type == 26 or type == 27:
            pass
        elif type == 32 or type == 33:
            pass
        elif type == 34:
            pass
        elif type == 35:
            pass
        elif type == 40 or type == 41:
            pass
        elif type == 42:
            pass
        elif type == 4 or type == 5:
            pass

    def terrain_battleback2_name(self, type):
        if type == 20 or type == 21:
            pass
        elif type == 22 or type == 30 or type == 38:
            pass
        elif type == 24 or type == 25 or type == 26 or (type == 27):
            pass
        elif type == 32 or type == 33:
            pass
        elif type == 34 or type == 35:
            pass
        elif type == 40 or type == 41:
            pass
        elif type == 42:
            pass
        elif type == 4 or type == 5:
            pass

    def default_battleback1_name(self):
        pass

    def default_battleback2_name(self):
        pass

    def ship_battleback1_name(self):
        pass

    def ship_battleback2_name(self):
        pass

    def autotile_type(self, z):
        return g.game_map.autotile_type(g.game_player.x(), g.game_player.y(), z)

    def center_sprite(self, sprite):
        sprite.ox = sprite.bitmap().width() / 2
        sprite.oy = sprite.bitmap().height() / 2
        sprite.x = Graphics.width() / 2
        sprite.y = Graphics.height() / 2

    def create_enemies(self):
        self._enemy_sprites = g.game_troop.members().reverse().collect()

    def create_actors(self):
        self._actor_sprites = Array(4, lambda: Sprite_Battler(self._viewport1))

    def create_pictures(self):
        self._picture_sprites = Array([])

    def create_timer(self):
        self._timer_sprite = Sprite_Timer(self._viewport2)

    def dispose(self):
        self.dispose_battleback1()
        self.dispose_battleback2()
        self.dispose_enemies()
        self.dispose_actors()
        self.dispose_pictures()
        self.dispose_timer()
        return self.dispose_viewports()

    def dispose_battleback1(self):
        self._back1_sprite.bitmap().dispose()
        return self._back1_sprite.dispose()

    def dispose_battleback2(self):
        self._back2_sprite.bitmap().dispose()
        return self._back2_sprite.dispose()

    def dispose_enemies(self):

        def _block_1018(sprite):
            return sprite.dispose()
        return _RGSS.each(self._enemy_sprites, _block_1018)

    def dispose_actors(self):

        def _block_1019(sprite):
            return sprite.dispose()
        return _RGSS.each(self._actor_sprites, _block_1019)

    def dispose_pictures(self):

        def _block_1020(sprite):
            return sprite.dispose()
        return _RGSS.each(self._picture_sprites.compact(), _block_1020)

    def dispose_timer(self):
        return self._timer_sprite.dispose()

    def dispose_viewports(self):
        self._viewport1.dispose()
        self._viewport2.dispose()
        return self._viewport3.dispose()

    def update(self):
        self.update_battleback1()
        self.update_battleback2()
        self.update_enemies()
        self.update_actors()
        self.update_pictures()
        self.update_timer()
        return self.update_viewports()

    def update_battleback1(self):
        return self._back1_sprite.update()

    def update_battleback2(self):
        return self._back2_sprite.update()

    def update_enemies(self):

        def _block_1021(sprite):
            return sprite.update()
        return _RGSS.each(self._enemy_sprites, _block_1021)

    def update_actors(self):

        def _block_1022(sprite, i):
            sprite.battler = g.game_party.members()[i]
            return sprite.update()
        return self._actor_sprites.each_with_index(_block_1022)

    def update_pictures(self):

        def _block_1023(pic):
            try:
                self._picture_sprites[pic.number()] = self._picture_sprites[pic.number()] or Sprite_Picture(self._viewport2, pic)
            except Exception:
                self._picture_sprites[pic.number()] = Sprite_Picture(self._viewport2, pic)
            return self._picture_sprites[pic.number()].update()
        return _RGSS.each(g.game_troop.screen().pictures(), _block_1023)

    def update_timer(self):
        return self._timer_sprite.update()

    def update_viewports(self):
        self._viewport1.tone().set(g.game_troop.screen().tone())
        self._viewport1.ox = g.game_troop.screen().shake()
        self._viewport2.color().set(g.game_troop.screen().flash_color())
        self._viewport3.color().set(0, 0, 0, 255 - g.game_troop.screen().brightness())
        self._viewport1.update()
        self._viewport2.update()
        return self._viewport3.update()

    def battler_sprites(self):
        return self._enemy_sprites + self._actor_sprites

    def animation_is(self):

        def _block_1024(sprite):
            return sprite.animation_is()
        return self.battler_sprites().any_is(_block_1024)

    def effect_is(self):

        def _block_1025(sprite):
            return sprite.effect_is()
        return self.battler_sprites().any_is(_block_1025)
Spriteset_Battle = _reopen_class(Spriteset_Battle, _base_Spriteset_Battle)