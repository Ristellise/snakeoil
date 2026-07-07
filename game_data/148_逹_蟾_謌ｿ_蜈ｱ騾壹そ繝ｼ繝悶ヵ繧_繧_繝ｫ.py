# Transpiled by SnakeOil
_base_SUI = globals().get('SUI', RubyObject)

class SUI(_base_SUI):
    _base_COMMON_SAVE = globals().get('COMMON_SAVE', RubyObject)

    class COMMON_SAVE(_base_COMMON_SAVE):
        COMMON_FILE = RubyString('savec.rvdata')
    COMMON_SAVE = _reopen_class(COMMON_SAVE, _base_COMMON_SAVE)
SUI = _reopen_class(SUI, _base_SUI)
_base_Common_Save = globals().get('Common_Save', RubyObject)

class Common_Save(_base_Common_Save):

    def __init__(self):
        self._data = Hash({})
        if _ruby_truthy(FileTest.exist_is(SUI.COMMON_SAVE.COMMON_FILE)):
            self.load()

    def check(self, id):
        self._data.include_is(id)
        return self._data[id]

    def set(self, id, flg=False):
        if not _ruby_truthy(self.check(id) == flg):
            _aset(self._data, id, flg)
            return self.save()

    def get_num(self, id):
        self._data.include_is(id)
        return self._data[id]

    def set_num(self, id, num=-1):
        if not _ruby_truthy(self.get_num(id) == num):
            _aset(self._data, id, num)
            return self.save()

    def save(self):
        return save_data(self._data, SUI.COMMON_SAVE.COMMON_FILE)

    def load(self):
        self._data = load_data(SUI.COMMON_SAVE.COMMON_FILE)
Common_Save = _reopen_class(Common_Save, _base_Common_Save)
_base_DataManager = globals().get('DataManager', object)

class DataManager(_base_DataManager):
    sui_init = locals().get('init') or getattr(_base_DataManager, 'init', None)

    @_classmethod
    def init(self):
        g.savec = Common_Save()
        return self.sui_init()
DataManager = _reopen_class(DataManager, _base_DataManager)