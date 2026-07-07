# Transpiled by SnakeOil
_base_MOG_MUSIC_ROOM = globals().get('MOG_MUSIC_ROOM', RubyObject)

class MOG_MUSIC_ROOM(_base_MOG_MUSIC_ROOM):
    FORCE_HIDE_MUSIC = Array([])
    HIDE_UNAVAILABLE_MUSIC = False
    MUSIC_INFO = Hash({RubyString('Town5'): RubyString('Title Screen Theme (by Enterbrain)'), RubyString('Field1'): RubyString('Town Theme (by Enterbrain)'), RubyString('Battle6'): RubyString('Battle Theme 3 (by Enterbrain)'), RubyString('Boss_Theme'): RubyString('Boss Theme (by Freedom House)'), RubyString('Battle_Theme'): RubyString('Battle Theme 1 (by Freedom House)'), RubyString('Battle_Theme2'): RubyString('Battle Theme 2 (by Freedom House)'), RubyString('Main_Theme'): RubyString('Main Theme (by Freedom House)')})
    MUSIC_LIST_POSITION_TEXT = Array([0, 200])
    MUSIC_LIST_POSITION_LAYOUT = Array([0, 195])
    MUSICLIST_FADE_TIME = 1
    CHARACTER_SPRITE = False
    CHARACTER_ANIMATION_SPEED = 30
    CHARACTER_POSITION = Array([300, 140])
    COMPLETED_WORD = RubyString('Completed')
    INFO_POSITION = Array([0, 373])
    INCLUDE_RTP = True
    RTP_PATH = RubyString('C:/Program Files (x86)/Common Files/Enterbrain/RGSS3/RPGVXAce/Audio/BGM/')
    MENU_COMMAND = True
    MENU_COMMAND_NAME = RubyString('Music Room')
MOG_MUSIC_ROOM = _reopen_class(MOG_MUSIC_ROOM, _base_MOG_MUSIC_ROOM)
if _ruby_truthy(g.imported is None):
    g.imported = Hash({})
_aset(g.imported, 'mog_music_room', True)
_base_Game_System = globals().get('Game_System', RubyObject)

class Game_System(_base_Game_System):
    attr_accessor('music_book_list')
    attr_accessor('avaliable_music_list')
    mog_music_book_initialize = locals().get('__init__') or getattr(_base_Game_System, '__init__', None)

    def __init__(self):
        self.mog_music_book_initialize()
        self.music_book_setup()

    def music_book_setup(self):
        if _ruby_truthy(not SceneManager.scene_is_is(Scene_Title)):
            return
        self._music_book_list = Array([])
        self._avaliable_music_list = Array([])
        if _ruby_truthy(g.data_system.title_bgm().name() != RubyString('')):
            self._music_book_list.push(Array([g.data_system.title_bgm().name(), True]))
        path = RubyString('Audio/BGM/')
        self.make_music_list(path)
        if _ruby_truthy(MOG_MUSIC_ROOM.INCLUDE_RTP):
            path = MOG_MUSIC_ROOM.RTP_PATH
            return self.make_music_list(path)

    def make_music_list(self, path):
        if _ruby_truthy(not File.directory_is(path)):
            return
        list = Dir.entries(path)
        for i in range(2, len(list)):
            file_name = File.basename(str(list[i]), RubyString('.*'))
            if not _ruby_truthy(self.repeated_song_is(file_name)):
                self._music_book_list.push(Array([file_name, False]))

    def repeated_song_is(self, file_name):
        for i in MOG_MUSIC_ROOM.FORCE_HIDE_MUSIC:
            if _ruby_truthy(file_name == i):
                return True
        for i in range(0, len(self._music_book_list)):
            if _ruby_truthy(self._music_book_list[i].include_is(file_name)):
                return True
        return False

    def make_avaliable_music_list(self):
        self._avaliable_music_list = Array([])
        for i in self._music_book_list:
            if _ruby_truthy(i[1]):
                self._avaliable_music_list.push(i)
Game_System = _reopen_class(Game_System, _base_Game_System)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def music_room(self):
        return SceneManager.call(Scene_Music_Box)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Audio = globals().get('Audio', object)

class Audio(_base_Audio):
    mog_music_box_bgm_play = locals().get('bgm_play') or getattr(_base_Audio, 'bgm_play', None)

    @_classmethod
    def bgm_play(self, filename, volume, pitch, pos=0):
        self.mog_music_box_bgm_play(filename, volume, pitch, pos)
        return self.check_music_book(filename)

    @_classmethod
    def check_music_book(self, filename):
        if _ruby_truthy(g.game_system.music_book_list() == None):
            return
        if _ruby_truthy(filename == None or filename == RubyString('')):
            return
        path = RubyString('Audio/BGM/')
        for i in range(0, len(g.game_system.music_book_list())):
            song_name = str(path) + str(g.game_system.music_book_list()[i][0])
            if _ruby_truthy(str(song_name) == str(filename)):
                _aset(g.game_system.music_book_list()[i], 1, True)
                break
Audio = _reopen_class(Audio, _base_Audio)
_base_Cache = globals().get('Cache', RubyObject)

class Cache(_base_Cache):

    @_classmethod
    def music_cover(self, filename):
        return self.load_bitmap(RubyString('Graphics/Music_Room/'), filename)
Cache = _reopen_class(Cache, _base_Cache)
_base_RPG_FileTest = globals().get('RPG_FileTest', RubyObject)

class RPG_FileTest(_base_RPG_FileTest):

    @_classmethod
    def music_cover_exist_is(self, filename):
        return _rescue(lambda: Cache.music_cover(filename), False)
RPG_FileTest = _reopen_class(RPG_FileTest, _base_RPG_FileTest)
_base_Window_Music_List = globals().get('Window_Music_List', Window_Selectable)

class Window_Music_List(_base_Window_Music_List):
    include(lambda: MOG_MUSIC_ROOM)

    def __init__(self):
        super().__init__(0, 0, Graphics.width(), 155)
        self.opacity = 0
        self._index = -1
        if _ruby_truthy(self.HIDE_UNAVAILABLE_MUSIC):
            self._music_list = g.game_system.avaliable_music_list()
        else:
            self._music_list = g.game_system.music_book_list()
        self._item_max = len(self._music_list)
        self.refresh()
        self.select(0)
        self.activate()

    def refresh(self):
        if _ruby_truthy(self.contents() != None):
            self.contents().dispose()
            self.contents = None
        if _ruby_truthy(self._item_max > 0):
            self.contents = Bitmap(self.width() - 32, 24 * self._item_max)
            for i in range(0, self._item_max):
                self.draw_item(i)
            return
        self.contents = Bitmap(self.width() - 32, 24)
        return self.contents().draw_text(self.x(), self.y(), Graphics.width() - 32, 32, RubyString('No Data'), 0)

    def draw_item(self, index):
        x = 0
        y = 24 * index
        if _ruby_truthy(self._music_list[index][1]):
            self.change_color(self.normal_color(), True)
            music_name = _rescue(lambda: self.MUSIC_INFO[str(self._music_list[index][0])], None)
            if _ruby_truthy(music_name == None):
                music_name = str(self._music_list[index][0])
            music = RubyString('N') + str(sprintf(RubyString('%02d'), index + 1)) + RubyString(' - ') + str(music_name)
        else:
            self.change_color(self.normal_color(), False)
            music = RubyString('N') + str(sprintf(RubyString('%02d'), index + 1)) + RubyString(' - Not Available')
        return self.contents().draw_text(x, y, Graphics.width() - 32, 32, music, 0)

    def col_max(self):
        return 1

    def item_max(self):
        return 0 if _ruby_truthy(self._item_max == None) else self._item_max
Window_Music_List = _reopen_class(Window_Music_List, _base_Window_Music_List)
_base_Scene_Music_Box = globals().get('Scene_Music_Box', RubyObject)

class Scene_Music_Box(_base_Scene_Music_Box):
    include(lambda: MOG_MUSIC_ROOM)

    def main(self):
        self.execute_dispose()
        self.create_music_list()
        self.create_layout()
        self.create_sprite_now_playing()
        self.create_character()
        self.execute_loop()
        return self.execute_dispose()

    def execute_loop(self):
        Graphics.transition()

        def _block_1501():
            Graphics.update()
            Input.update()
            self.update()
            if _ruby_truthy(SceneManager.scene() != self):
                raise BreakFromBlock()
        return loop(_block_1501)

    def create_layout(self):
        self._background = Sprite()
        self._background.z = 1
        self.make_background_zero()
        self._layout = Sprite()
        self._layout.bitmap = Cache.music_cover(RubyString('Layout'))
        self._layout.z = 90
        self._old_index = -1

    def create_sprite_now_playing(self):
        self._now_playing = Plane()
        self._now_playing.bitmap = Bitmap(Graphics.width(), Graphics.height())
        self._now_playing.z = 100
        self.check_completion()
        return self.make_now_playing(True)

    def check_completion(self):
        comp = 0
        for i in range(0, len(g.game_system.music_book_list())):
            if _ruby_truthy(g.game_system.music_book_list()[i][1]):
                comp += 1
        if _ruby_truthy(len(g.game_system.music_book_list()) > 0):
            self._completed = RubyString('( ') + self.COMPLETED_WORD + RubyString(' ') + str((float(comp) / len(g.game_system.music_book_list()) * 100).truncate()) + RubyString('% )')
        else:
            self._completed = RubyString('( ') + self.COMPLETED_WORD + RubyString(' )')

    def screen_rev_x(self):
        return Graphics.width() - 544

    def screen_rev_y(self):
        return Graphics.height() - 416

    def create_character(self):
        if _ruby_truthy(not self.CHARACTER_SPRITE):
            return
        self._character_index = 0
        self._character_animation_speed = 0
        self._character = Sprite()
        self._character.z = 80
        self._character_image = Cache.music_cover(RubyString('Character'))
        self._character_frame_max = self._character_image.width() / self._character_image.height()
        self._character_width = self._character_image.width() / self._character_frame_max
        self._character.bitmap = Bitmap(self._character_width, self._character_image.height())
        self._character.x = self.CHARACTER_POSITION[0] + self.screen_rev_x()
        self._character.y = self.CHARACTER_POSITION[1] + self.screen_rev_y()
        return self.make_character_bitmap()

    def make_now_playing(self, init=False):
        self._now_playing.bitmap().clear()
        self._now_playing.bitmap().font().size = 20
        self._now_playing.bitmap().font().bold = True
        music_name = _rescue(lambda: self.MUSIC_INFO[str(self.song_name())], None)
        if _ruby_truthy(music_name == None):
            music_name = self.song_name()
        text = str(music_name) + RubyString('   ') + self._completed
        if _ruby_truthy(init):
            text = self._completed
        self._now_playing.bitmap().draw_text(self.INFO_POSITION[0] + self.screen_rev_x(), self.INFO_POSITION[1] + self.screen_rev_y(), Graphics.width(), 32, str(text), 1)
        self._now_playing.opacity = 0

    def make_background_zero(self):
        if _ruby_truthy(self._background.bitmap() != None):
            self._background.bitmap().dispose()
            self._background.bitmap = None
        if _ruby_truthy(RPG_FileTest.music_cover_exist_is(RubyString('Background'))):
            self._background.bitmap = Cache.music_cover(RubyString('Background'))
            self._background.ox = self._background.bitmap().width() / 2
            self._background.oy = self._background.bitmap().height() / 2
            self._background.x = Graphics.width() / 2
            self._background.y = Graphics.height() / 2
        else:
            self._background.bitmap = Cache.music_cover(RubyString(''))

    def make_background(self):
        if _ruby_truthy(self._background.bitmap() != None):
            self._background.bitmap().dispose()
            self._background.bitmap = None
        if _ruby_truthy(RPG_FileTest.music_cover_exist_is(self.song_name())):
            self._background.bitmap = Cache.music_cover(self.song_name())
            self._background.ox = self._background.width() / 2
            self._background.oy = self._background.height() / 2
            self._background.x = Graphics.width() / 2
            self._background.y = Graphics.height() / 2
        else:
            self._background.bitmap = Cache.music_cover(RubyString(''))
        self._background.opacity = 0

    def song_name(self):
        if _ruby_truthy(len(self._music_list) == 0):
            return RubyString('')
        return str(self._music_list[self._music_list_window.index()][0])

    def create_music_list(self):
        g.game_system.make_avaliable_music_list()
        if _ruby_truthy(self.HIDE_UNAVAILABLE_MUSIC):
            self._music_list = g.game_system.avaliable_music_list()
        else:
            self._music_list = g.game_system.music_book_list()
        self._stop = True
        self._layout2 = Sprite()
        self._layout2.bitmap = Cache.music_cover(RubyString('Layout2'))
        self._layout_org_position = Array([self.MUSIC_LIST_POSITION_LAYOUT[0], self.MUSIC_LIST_POSITION_LAYOUT[1] + self.screen_rev_y()])
        self._layout2.y = self._layout_org_position[1]
        self._layout2.z = 90
        self._music_list_window = Window_Music_List()
        self._music_list_window.z = 100
        self._music_list_window_org = Array([self.MUSIC_LIST_POSITION_TEXT[0], self.MUSIC_LIST_POSITION_TEXT[1] + self.screen_rev_y()])
        self._music_list_window.y = self._music_list_window_org[1]
        self._music_index = self._music_list_window.index()
        self._fade_max = 60 + 60 * self.MUSICLIST_FADE_TIME
        self._fade_time = self._fade_max
        self._music_list_window.x = -Graphics.width()
        self._music_list_window.contents_opacity = 0
        self._layout2.x = -Graphics.width()
        self._layout2.opacity = 0

    def __init__(self):
        BattleManager.save_bgm_and_bgs()
        RPG.BGM.fade(2 * 1000)
        RPG.BGS.fade(2 * 1000)
        self._w_visible = True

    def execute_dispose(self):
        if _ruby_truthy(self._layout == None):
            return
        Graphics
        self._music_list_window.dispose()
        if _ruby_truthy(self._background.bitmap() != None):
            self._background.bitmap().dispose()
        self._background.dispose()
        self._layout.bitmap().dispose()
        self._layout.dispose()
        self._layout = None
        self._layout2.bitmap().dispose()
        self._layout2.dispose()
        self._now_playing.bitmap().dispose()
        self._now_playing.dispose()
        if _ruby_truthy(self.CHARACTER_SPRITE):
            self._character.bitmap().dispose()
            self._character.dispose()
            self._character_image.dispose()
        RPG.BGM.stop()
        return BattleManager.replay_bgm_and_bgs()

    def hide_layout(self):
        Sound.play_ok()
        self._w_visible = False if _ruby_truthy(self._w_visible == True) else True
        self._fade_time = self._fade_max if _ruby_truthy(self._w_visible) else 0
        self._layout.visible = self._w_visible
        if _ruby_truthy(self.CHARACTER_SPRITE):
            self._character.visible = self._w_visible

    def update(self):
        self.update_commands()
        return self.update_animation()

    def update_animation(self):
        self._now_playing.opacity += 2
        self._now_playing.ox += 1
        self.update_list_fade()
        self.update_character_animation()
        return self.update_background_animation()

    def update_background_animation(self):
        self._background.opacity += 1

    def update_character_animation(self):
        if _ruby_truthy(not self.CHARACTER_SPRITE or self._stop):
            return
        self._character_animation_speed += 1
        if _ruby_truthy(self._character_animation_speed > self.CHARACTER_ANIMATION_SPEED):
            self._character_animation_speed = 0
            self._character_index += 1
            if _ruby_truthy(self._character_index >= self._character_frame_max):
                self._character_index = 0
            return self.make_character_bitmap()

    def make_character_bitmap(self):
        self._character.bitmap().clear()
        src_rect_back = Rect(self._character_width * self._character_index, 0, self._character_width, self._character_image.height())
        return self._character.bitmap().blt(0, 0, self._character_image, src_rect_back)

    def update_list_fade(self):
        if _ruby_truthy(self.moved_is()):
            self._fade_time = self._fade_max
        slide_speed = 5
        fade_speed = 3
        if _ruby_truthy(self._fade_time > 0):
            if not _ruby_truthy(self._stop):
                self._fade_time -= 1
            self._layout2.opacity += fade_speed * 2
            self._music_list_window.contents_opacity += fade_speed * 2
            if _ruby_truthy(self._music_list_window.x() < self._music_list_window_org[0]):
                self._music_list_window.x += slide_speed * 2
                self._layout2.x += slide_speed * 2
                if _ruby_truthy(self._music_list_window.x() >= self._music_list_window_org[0]):
                    self._music_list_window.x = self._music_list_window_org[0]
                    self._layout2.x = self._layout_org_position[0]
        else:
            self._music_list_window.x -= slide_speed
            self._music_list_window.contents_opacity -= fade_speed
            self._layout2.x -= slide_speed
            self._layout2.opacity -= fade_speed
            if _ruby_truthy(self._music_list_window.x() < -Graphics.width()):
                self._music_list_window.x = -Graphics.width()
                self._music_list_window.contents_opacity = 0
                self._layout2.x = -Graphics.width()
                self._layout2.opacity = 0

    def moved_is(self):
        if _ruby_truthy(Input.trigger_is('C')):
            return True
        if _ruby_truthy(Input.trigger_is('B')):
            return True
        if _ruby_truthy(Input.trigger_is('X')):
            return True
        if _ruby_truthy(Input.trigger_is('R')):
            return True
        if _ruby_truthy(Input.trigger_is('L')):
            return True
        if _ruby_truthy(Input.press_is(Input.dir4())):
            return True
        return False

    def update_commands(self):
        self._music_list_window.update()
        if _ruby_truthy(Input.trigger_is('B')):
            return self.return_to_scene()
        elif _ruby_truthy(Input.trigger_is('C')):
            return self.play_song()
        elif _ruby_truthy(Input.trigger_is('X')):
            return self.stop_song()
        elif _ruby_truthy(Input.trigger_is('Y')):
            return self.hide_layout()
        elif True:
            pass

    def return_to_scene(self):
        if _ruby_truthy(self._fade_time == 0 and self._layout2.opacity() == 0):
            return
        Sound.play_cancel()
        return SceneManager.return_()

    def index_changed_is(self):
        if _ruby_truthy(self._old_index != self._music_list_window.index()):
            self._old_index = self._music_list_window.index()
            return True
        return False

    def play_song(self):
        if _ruby_truthy(len(self._music_list) == 0):
            return
        if _ruby_truthy(self._fade_time == 0 and self._layout2.opacity() == 0):
            return
        if _ruby_truthy(self._music_list[self._music_list_window.index()][1]):
            if _ruby_truthy(self.index_changed_is() or self._stop):
                Sound.play_ok()
                self._stop = False
                self.make_background()
                return self.make_now_playing()
        else:
            return Sound.play_buzzer()

    def stop_song(self):
        Sound.play_ok()
        self._stop = True
        RPG.BGM.fade(3 * 1000)
        return self.make_now_playing(True)
Scene_Music_Box = _reopen_class(Scene_Music_Box, _base_Scene_Music_Box)
if _ruby_truthy(MOG_MUSIC_ROOM.MENU_COMMAND):
    _base_Window_MenuCommand = globals().get('Window_MenuCommand', Window_Command)

    class Window_MenuCommand(_base_Window_MenuCommand):
        mog_musicbox_add_main_commands = locals().get('add_main_commands') or getattr(_base_Window_MenuCommand, 'add_main_commands', None)

        def add_main_commands(self):
            return self.mog_musicbox_add_main_commands()
    Window_MenuCommand = _reopen_class(Window_MenuCommand, _base_Window_MenuCommand)
    _base_Scene_Menu = globals().get('Scene_Menu', Scene_MenuBase)

    class Scene_Menu(_base_Scene_Menu):
        mog_musicbox_create_command_window = locals().get('create_command_window') or getattr(_base_Scene_Menu, 'create_command_window', None)

        def create_command_window(self):
            self.mog_musicbox_create_command_window()
            return self._command_window.set_handler('musicbox', self.method('Music_Box'))

        def Music_Box(self):
            return SceneManager.call(Scene_Music_Box)
    Scene_Menu = _reopen_class(Scene_Menu, _base_Scene_Menu)