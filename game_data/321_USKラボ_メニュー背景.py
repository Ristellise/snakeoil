# Transpiled by SnakeOil
_base_BackgroundManager = globals().get('BackgroundManager', RubyObject)

class BackgroundManager(_base_BackgroundManager):
    BackGroundPicture = Hash({Scene_Menu: Hash({'picture': RubyString('Graphics/Titles1/Universe.png'), 'window': False}), Scene_Item: Hash({'picture': RubyString('Graphics/Parallaxes/BlueSky.png'), 'window': False}), Scene_Skill: Hash({'picture': RubyString(''), 'window': False}), Scene_Equip: Hash({'picture': RubyString(''), 'window': False}), Scene_Status: Hash({'picture': RubyString(''), 'window': False}), Scene_Save: Hash({'picture': RubyString(''), 'window': False}), Scene_Load: Hash({'picture': RubyString(''), 'window': False}), Scene_End: Hash({'picture': RubyString(''), 'window': False}), Scene_ItemDictionary: Hash({'picture': RubyString('Graphics/Music_Room/Background.jpg'), 'window': True}), Scene_Medal: Hash({'picture': RubyString('Graphics/Music_Room/Background.jpg'), 'window': True}), Scene_Name: Hash({'picture': RubyString(''), 'window': False}), Scene_DistributeParameter: Hash({'picture': RubyString('Graphics/Menus/Equip/Background.jpg'), 'window': True})})

    @_classmethod
    def non_picture_is(self, _class):
        if not _ruby_truthy(self.BackGroundPicture.include_is(_class)):
            return True
        return self.BackGroundPicture[_class]['picture'].empty_is()

    @_classmethod
    def non_window_is(self, _class):
        if not _ruby_truthy(self.BackGroundPicture.include_is(_class)):
            return False
        return self.BackGroundPicture[_class]['window']

    @_classmethod
    def picture(self, _class):
        return Bitmap(self.BackGroundPicture[_class]['picture'])
BackgroundManager = _reopen_class(BackgroundManager, _base_BackgroundManager)
_base_Scene_MenuBase = globals().get('Scene_MenuBase', RubyObject)

class Scene_MenuBase(_base_Scene_MenuBase):
    usk_bkgd_create_background = locals().get('create_background') or getattr(_base_Scene_MenuBase, 'create_background', None)

    def create_background(self):
        if _ruby_truthy(BackgroundManager.non_picture_is(self.class_())):
            return self.usk_bkgd_create_background()
        else:
            self._background_sprite = Plane()
            self._background_sprite.bitmap = BackgroundManager.picture(self.class_())
    usk_bkgd_post_start = locals().get('post_start') or getattr(_base_Scene_MenuBase, 'post_start', None)

    def post_start(self):
        if _ruby_truthy(BackgroundManager.non_window_is(self.class_())):

            def _block_1537(varname):
                ivar = self.instance_variable_get(varname)
                if _ruby_truthy(isinstance(ivar, Window)):
                    ivar.opacity = 0
            _RGSS.each(self.instance_variables(), _block_1537)
        return self.usk_bkgd_post_start()
Scene_MenuBase = _reopen_class(Scene_MenuBase, _base_Scene_MenuBase)
_base_Window_MenuActor = globals().get('Window_MenuActor', Window_MenuStatus)

class Window_MenuActor(_base_Window_MenuActor):
    usk_bkgd_window_width = locals().get('window_width') or getattr(_base_Window_MenuActor, 'window_width', None)

    def window_width(self):
        if _ruby_truthy(BackgroundManager.non_window_is(SceneManager.scene().class_())):
            return Graphics.width()
        else:
            return self.usk_bkgd_window_width()
Window_MenuActor = _reopen_class(Window_MenuActor, _base_Window_MenuActor)