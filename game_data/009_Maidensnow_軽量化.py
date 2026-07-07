# Transpiled by SnakeOil
_base_Cache = globals().get('Cache', RubyObject)

class Cache(_base_Cache):
    PATH_ANIMATIONS = RubyString('Graphics/Animations/')
    PATH_BATTLERS = RubyString('Graphics/Battlers/')
    PATH_CHARACTERS = RubyString('Graphics/Characters/')
    PATH_FACES = RubyString('Graphics/Faces/')
    PATH_PARALLAXES = RubyString('Graphics/Parallaxes/')
    PATH_PICTURES = RubyString('Graphics/Pictures/')
    PATH_SISTEM = RubyString('Graphics/System/')

    @_classmethod
    def animation(self, filename, hue):
        return self.load_bitmap(self.PATH_ANIMATIONS, filename, hue)

    @_classmethod
    def battler(self, filename, hue):
        return self.load_bitmap(self.PATH_BATTLERS, filename, hue)

    @_classmethod
    def character(self, filename):
        return self.load_bitmap(self.PATH_CHARACTERS, filename)

    @_classmethod
    def face(self, filename):
        return self.load_bitmap(self.PATH_FACES, filename)

    @_classmethod
    def parallax(self, filename):
        return self.load_bitmap(self.PATH_PARALLAXES, filename)

    @_classmethod
    def picture(self, filename):
        return self.load_bitmap(self.PATH_PICTURES, filename)

    @_classmethod
    def system(self, filename):
        return self.load_bitmap(self.PATH_SISTEM, filename)

    @_classmethod
    def put_bitmap(self, name, width, height):
        if _ruby_truthy(not self._cache.key_is(name) or self._cache[name].disposed_is()):
            return (True, Bitmap(width, height))
        elif _ruby_truthy(self._cache[name].width() != width or self._cache[name].height() != height):
            self._cache[name].dispose()
            return (True, Bitmap(width, height))
        else:
            return (False, self._cache[name])
    if not _ruby_truthy(g._at):
        clear_for_tmpfilepaths = locals().get('clear') or getattr(_base_Cache, 'clear', None)

    @_classmethod
    def clear(self):
        self.clear_for_tmpfilepaths()
        return self.TMP_FILEPATHS.clear()
    TMP_FILEPATHS = Hash.new(block=lambda has, thread: _aset(has, thread, RubyString('')))

    @_classmethod
    def load_bitmap(self, folder_name, filename, hue=0):
        try:
            self._cache = self._cache or Hash()
        except Exception:
            self._cache = Hash()
        path = self.TMP_FILEPATHS[Thread.current()].clear().concat(folder_name).concat(filename)
        if _ruby_truthy(not self._cache.key_is(path) or self._cache[path].disposed_is()):
            patf = path.dup()
            if _ruby_truthy(filename.empty_is()):
                _aset(self._cache, patf, Bitmap(32, 32).set_filename(patf))
            else:
                _aset(self._cache, patf, Bitmap(patf).set_filename(patf))
        if _ruby_truthy(hue == 0):
            return self._cache[path]
        else:
            try:
                self._cache['has'] = self._cache['has'] or Hash()
            except Exception:
                self._cache['has'] = Hash()
            try:
                self._cache['has'][path] = self._cache['has'][path] or Hash({})
            except Exception:
                self._cache['has'][path] = Hash({})
            if _ruby_truthy(not self._cache['has'][path].key_is(hue) or self._cache['has'][path][hue].disposed_is()):
                _aset(self._cache['has'][path], hue, self._cache[path].clone())
                self._cache['has'][path][hue].hue_change(hue)
            return self._cache['has'][path][hue]
Cache = _reopen_class(Cache, _base_Cache)
_base_Bitmap = globals().get('Bitmap', RubyObject)

class Bitmap(_base_Bitmap):
    attr_reader('filename', 'basename')

    def set_basename(self, v):
        self._basename = v
        return self

    def set_filename(self, v):
        self._filename = v
        return self

    def to_s(self):
        self._filename
        super().to_s()
        self._filename
        return super().to_s()
Bitmap = _reopen_class(Bitmap, _base_Bitmap)
_base_NilClass = globals().get('NilClass', RubyObject)

class NilClass(_base_NilClass):

    def disposed_is(self):
        pass
NilClass = _reopen_class(NilClass, _base_NilClass)