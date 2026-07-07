# Transpiled by SnakeOil
_base_Game_Pictures = globals().get('Game_Pictures', RubyObject)

class Game_Pictures(_base_Game_Pictures):

    def __init__(self):
        self._data = Array([])

    def __getitem__(self, number):
        try:
            self._data[number] = self._data[number] or Game_Picture(number)
        except Exception:
            self._data[number] = Game_Picture(number)

    def each(self, _yield_block=None):
        if _ruby_truthy(_yield_block is not None):

            def _block_848(picture):
                return _yield_block(picture)
            return _RGSS.each(self._data.compact(), _block_848)
Game_Pictures = _reopen_class(Game_Pictures, _base_Game_Pictures)