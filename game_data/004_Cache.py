# Transpiled by SnakeOil
_base_Cache = globals().get('Cache', RubyObject)

class Cache(_base_Cache):

    @_classmethod
    def animation(self, filename, hue):
        return self.load_bitmap(RubyString('Graphics/Animations/'), filename, hue)

    @_classmethod
    def battleback1(self, filename):
        return self.load_bitmap(RubyString('Graphics/Battlebacks1/'), filename)

    @_classmethod
    def battleback2(self, filename):
        return self.load_bitmap(RubyString('Graphics/Battlebacks2/'), filename)

    @_classmethod
    def battler(self, filename, hue):
        return self.load_bitmap(RubyString('Graphics/Battlers/'), filename, hue)

    @_classmethod
    def character(self, filename):
        return self.load_bitmap(RubyString('Graphics/Characters/'), filename)

    @_classmethod
    def face(self, filename):
        return self.load_bitmap(RubyString('Graphics/Faces/'), filename)

    @_classmethod
    def parallax(self, filename):
        return self.load_bitmap(RubyString('Graphics/Parallaxes/'), filename)

    @_classmethod
    def picture(self, filename):
        return self.load_bitmap(RubyString('Graphics/Pictures/'), filename)

    @_classmethod
    def system(self, filename):
        return self.load_bitmap(RubyString('Graphics/System/'), filename)

    @_classmethod
    def tileset(self, filename):
        return self.load_bitmap(RubyString('Graphics/Tilesets/'), filename)

    @_classmethod
    def title1(self, filename):
        return self.load_bitmap(RubyString('Graphics/Titles1/'), filename)

    @_classmethod
    def title2(self, filename):
        return self.load_bitmap(RubyString('Graphics/Titles2/'), filename)

    @_classmethod
    def load_bitmap(self, folder_name, filename, hue=0):
        try:
            self._cache = self._cache or Hash({})
        except Exception:
            self._cache = Hash({})
        if _ruby_truthy(filename.empty_is()):
            return self.empty_bitmap()
        elif _ruby_truthy(hue == 0):
            return self.normal_bitmap(folder_name + filename)
        else:
            return self.hue_changed_bitmap(folder_name + filename, hue)

    @_classmethod
    def empty_bitmap(self):
        return Bitmap(32, 32)

    @_classmethod
    def normal_bitmap(self, path):
        if not _ruby_truthy(self.include_is(path)):
            _aset(self._cache, path, Bitmap(path))
        return self._cache[path]

    @_classmethod
    def hue_changed_bitmap(self, path, hue):
        key = Array([path, hue])
        if not _ruby_truthy(self.include_is(key)):
            _aset(self._cache, key, self.normal_bitmap(path).clone())
            self._cache[key].hue_change(hue)
        return self._cache[key]

    @_classmethod
    def include_is(self, key):
        return self._cache[key] and (not self._cache[key].disposed_is())

    @_classmethod
    def clear(self):
        try:
            self._cache = self._cache or Hash({})
        except Exception:
            self._cache = Hash({})
        self._cache.clear()
        return GC.start()
Cache = _reopen_class(Cache, _base_Cache)