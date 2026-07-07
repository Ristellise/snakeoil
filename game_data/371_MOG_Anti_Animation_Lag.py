# Transpiled by SnakeOil
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_anti_animation_lag', True)
_base_Game_Temp = globals().get('Game_Temp', RubyObject)

class Game_Temp(_base_Game_Temp):
    attr_accessor('animation_garbage')
    mog_anti_lag_animation_initialize = locals().get('__init__') or getattr(_base_Game_Temp, '__init__', None)

    def __init__(self):
        self._animation_garbage = Array([])
        self.mog_anti_lag_animation_initialize()
Game_Temp = _reopen_class(Game_Temp, _base_Game_Temp)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('anti_lag_animation')
    mog_antilag_animation_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self._anti_lag_animation = True
        self.mog_antilag_animation_initialize()
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_SceneManager = globals().get('SceneManager', object)

class SceneManager(_base_SceneManager):
    mog_anti_lag_animation_call = locals().get('call') or getattr(_base_SceneManager, 'call', None)

    @_classmethod
    def call(self, scene_class):
        self.mog_anti_lag_animation_call(scene_class)
        return self.dispose_animation_garbage()
    mog_anti_lag_animation_goto = locals().get('goto') or getattr(_base_SceneManager, 'goto', None)

    @_classmethod
    def goto(self, scene_class):
        self.mog_anti_lag_animation_goto(scene_class)
        return self.dispose_animation_garbage()

    @_classmethod
    def dispose_animation_garbage(self):
        if _ruby_truthy(g.game_temp.animation_garbage() == None):
            return
        for animation in g.game_temp.animation_garbage():
            animation.dispose()
        g.game_temp.animation_garbage = None
SceneManager = _reopen_class(SceneManager, _base_SceneManager)
_base_Game_Map = globals().get('Game_Map', RubyObject)

class Game_Map(_base_Game_Map):
    mog_anti_lag_animation_setup = locals().get('setup') or getattr(_base_Game_Map, 'setup', None)

    def setup(self, map_id):
        SceneManager.dispose_animation_garbage()
        return self.mog_anti_lag_animation_setup(map_id)
Game_Map = _reopen_class(Game_Map, _base_Game_Map)
_base_Scene_Base = globals().get('Scene_Base', RubyObject)

class Scene_Base(_base_Scene_Base):
    mog_anti_lag_animation_terminate = locals().get('terminate') or getattr(_base_Scene_Base, 'terminate', None)

    def terminate(self):
        self.mog_anti_lag_animation_terminate()
        return SceneManager.dispose_animation_garbage()
Scene_Base = _reopen_class(Scene_Base, _base_Scene_Base)
_base_Sprite_Base = globals().get('Sprite_Base', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Base(_base_Sprite_Base):
    mog_anti_lag_animation_dispose_animation = locals().get('dispose_animation') or getattr(_base_Sprite_Base, 'dispose_animation', None)

    def dispose_animation(self):
        if _ruby_truthy(g.game_system.anti_lag_animation()):
            self.execute_animation_garbage()
            return
        return self.mog_anti_lag_animation_dispose_animation()

    def execute_animation_garbage(self):
        if _ruby_truthy(g.game_temp.animation_garbage() == None):
            g.game_temp.animation_garbage = Array([])
        if _ruby_truthy(self._ani_bitmap1):
            self.cls__reference_count[self._ani_bitmap1] -= 1
            if _ruby_truthy(self.cls__reference_count[self._ani_bitmap1] == 0):
                g.game_temp.animation_garbage().push(self._ani_bitmap1)
        if _ruby_truthy(self._ani_bitmap2):
            self.cls__reference_count[self._ani_bitmap2] -= 1
            if _ruby_truthy(self.cls__reference_count[self._ani_bitmap2] == 0):
                g.game_temp.animation_garbage().push(self._ani_bitmap2)
        if _ruby_truthy(self._ani_sprites):

            def _block_1656(sprite):
                return sprite.dispose()
            _RGSS.each(self._ani_sprites, _block_1656)
            self._ani_sprites = None
            self._animation = None
        self._ani_bitmap1 = None
        self._ani_bitmap2 = None
Sprite_Base = _reopen_class(Sprite_Base, _base_Sprite_Base)