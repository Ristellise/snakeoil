# Transpiled by SnakeOil
_base_Movie_Line = globals().get('Movie_Line', RubyObject)

class Movie_Line(_base_Movie_Line):
    BLS = 75
Movie_Line = _reopen_class(Movie_Line, _base_Movie_Line)
try:
    g.rsi = g.rsi or Hash({})
except Exception:
    g.rsi = Hash({})
_aset(g.rsi, RubyString('イベント上下黒帯描画'), True)
_base_Movie_Line = globals().get('Movie_Line', RubyObject)

class Movie_Line(_base_Movie_Line):

    def __init__(self):
        self.create_viewport()
        self.create_line()

    def create_viewport(self):
        self._viewport = Viewport()
        self._viewport.z = 150

    def create_line(self):
        bitmap = Bitmap(Graphics.width(), 39)
        bitmap.fill_rect(0, 0, bitmap.width(), bitmap.height(), Color(0, 0, 0, 255))
        self._up_line_sprite = Sprite(self._viewport)
        self._down_line_sprite = Sprite(self._viewport)
        self._up_line_sprite.bitmap = self._down_line_sprite.bitmap = bitmap
        self._up_line_sprite.y = -39
        self._down_line_sprite.y = Graphics.height()

    def dispose(self):
        self._up_line_sprite.bitmap().dispose()
        self._up_line_sprite.dispose()
        self._down_line_sprite.bitmap().dispose()
        return self._down_line_sprite.dispose()

    def update(self):
        if _ruby_truthy(g.game_switches[self.BLS] and g.game_map.interpreter().running_is()):
            return self.move_visible_line()
        else:
            return self.move_invisible_line()

    def line_height(self):
        return self._up_line_sprite.bitmap().height()

    def move_visible_line(self):
        if not _ruby_truthy(self._up_line_sprite.y() == 0):
            self._up_line_sprite.y = Array([self._up_line_sprite.y() + 3, 0]).min()
            self._down_line_sprite.y = Graphics.height() - (self.line_height() + self._up_line_sprite.y())

    def move_invisible_line(self):
        if not _ruby_truthy(self._up_line_sprite.y() == -self.line_height()):
            self._up_line_sprite.y = Array([self._up_line_sprite.y() - 3, -self.line_height()]).max()
            self._down_line_sprite.y = Graphics.height() - (self.line_height() + self._up_line_sprite.y())
Movie_Line = _reopen_class(Movie_Line, _base_Movie_Line)
_base_Spriteset_Map = globals().get('Spriteset_Map', RubyObject)

class Spriteset_Map(_base_Spriteset_Map):
    black_line_initialize = locals().get('__init__') or getattr(_base_Spriteset_Map, '__init__', None)

    def __init__(self):
        self.create_line()
        self.black_line_initialize()

    def create_line(self):
        self._movie_line = Movie_Line()
    black_line_dispose = locals().get('dispose') or getattr(_base_Spriteset_Map, 'dispose', None)

    def dispose(self):
        self.dispose_line()
        return self.black_line_dispose()

    def dispose_line(self):
        return self._movie_line.dispose()
    black_line_update = locals().get('update') or getattr(_base_Spriteset_Map, 'update', None)

    def update(self):
        self.update_line()
        return self.black_line_update()

    def update_line(self):
        return self._movie_line.update()
Spriteset_Map = _reopen_class(Spriteset_Map, _base_Spriteset_Map)