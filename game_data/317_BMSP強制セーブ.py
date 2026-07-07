# Transpiled by SnakeOil
_base_BMSP = globals().get('BMSP', RubyObject)

class BMSP(_base_BMSP):
    try:
        cls_includes = cls_includes or Hash({})
    except Exception:
        cls_includes = Hash({})
    _aset(cls_includes, 'ForcedSave', True)
    _base_ForcedSave = globals().get('ForcedSave', RubyObject)

    class ForcedSave(_base_ForcedSave):
        SaveType = False
        AccessNil = False
        EmptyNil = False
        OverrideIndex = 1
        cls_last_access = None

        @_classmethod
        def last_access(self):
            pass

        @_classmethod
        def set_last_access(self, index):
            self.cls_last_access = index
        _base_Interface = globals().get('Interface', RubyObject)

        class Interface(_base_Interface):
            include(lambda: ForcedSave)
            FS = _self_ref('Interface')

            @_classmethod
            def force_save(self, index=None):
                if _ruby_truthy(g.game_party.in_battle()):
                    return 0
                if _ruby_truthy(index):
                    if _ruby_truthy(index <= 0):
                        return 0
                    if _ruby_truthy(index > DataManager.savefile_max()):
                        return 0
                    DataManager.save_game(index - 1)
                    return index
                if _ruby_truthy(self.SaveType):
                    SceneManager.call(Scene_ForcedSave)
                    Fiber.yield_()
                    return self.cls_last_access + 1
                if _ruby_truthy(self.cls_last_access):
                    DataManager.save_game(self.cls_last_access)
                    return self.cls_last_access + 1
                if _ruby_truthy(self.AccessNil):
                    SceneManager.call(Scene_ForcedSave)
                    Fiber.yield_()
                    return self.cls_last_access + 1
                if ((index := DataManager.empty_file_index()), index is not None and index is not False)[1]:
                    DataManager.save_game(index)
                    return index + 1
                if _ruby_truthy(self.EmptyNil):
                    SceneManager.call(Scene_ForcedSave)
                    Fiber.yield_()
                    return self.cls_last_access + 1
                if _ruby_truthy(self.OverrideIndex):
                    index = self.OverrideIndex
                    if _ruby_truthy(index <= 0):
                        return 0
                    if _ruby_truthy(index > DataManager.savefile_max()):
                        return 0
                    DataManager.save_game(index - 1)
                    return index
                return 0
        Interface = _reopen_class(Interface, _base_Interface)
    ForcedSave = _reopen_class(ForcedSave, _base_ForcedSave)
BMSP = _reopen_class(BMSP, _base_BMSP)
_base_Scene_ForcedSave = globals().get('Scene_ForcedSave', Scene_Save)

class Scene_ForcedSave(_base_Scene_ForcedSave):

    def on_savefile_cancel(self):
        return Sound.play_buzzer()
Scene_ForcedSave = _reopen_class(Scene_ForcedSave, _base_Scene_ForcedSave)
_base_DataManager = globals().get('DataManager', RubyObject)

class DataManager(_base_DataManager):
    bmsp_forcedsave_init = locals().get('init') or getattr(_base_DataManager, 'init', None)

    @_classmethod
    def init(self):
        self.bmsp_forcedsave_init()
        BMSP.ForcedSave.last_access = None

    @_classmethod
    def save_file_exist_is(self, index):
        return File.exist_is(self.make_filename(index))

    @_classmethod
    def empty_file_index(self):

        def _block_1518(index):
            if not _ruby_truthy(self.save_file_exist_is(index)):
                return index
        _RGSS.times(self.savefile_max(), _block_1518)
        return None
    bmsp_forcedsave_save_game_without_rescue = locals().get('save_game_without_rescue') or getattr(_base_DataManager, 'save_game_without_rescue', None)

    @_classmethod
    def save_game_without_rescue(self, index):
        self.bmsp_forcedsave_save_game_without_rescue(index)
        BMSP.ForcedSave.last_access = self.last_savefile_index()
    bmsp_forcedsave_load_game_without_rescue = locals().get('load_game_without_rescue') or getattr(_base_DataManager, 'load_game_without_rescue', None)

    @_classmethod
    def load_game_without_rescue(self, index):
        self.bmsp_forcedsave_load_game_without_rescue(index)
        BMSP.ForcedSave.last_access = self.last_savefile_index()
DataManager = _reopen_class(DataManager, _base_DataManager)