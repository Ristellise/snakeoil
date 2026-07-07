# Transpiled by SnakeOil
_base_STRRGSS2 = globals().get('STRRGSS2', RubyObject)

class STRRGSS2(_base_STRRGSS2):
    STR27_FLIST = Hash({0: Array([RubyString('VL-PGothic-Regular'), False, False, False, True, Color(255, 255, 255), Color(64, 32, 128)]), 1: Array([RubyString('VL-PGothic-Regular'), False, False, False, True, Color(255, 255, 255), Color(64, 32, 128)])})
STRRGSS2 = _reopen_class(STRRGSS2, _base_STRRGSS2)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def text_picture(self, text, p=0, size=20):
        strfp = STRRGSS2.STR27_FLIST[p]
        font = Font(strfp[0], size)
        font.bold = strfp[1]
        font.italic = strfp[2]
        font.shadow = strfp[3]
        font.color = strfp[5]
        text.gsub_bang('[\\\\t\\\\n\\\\r\\\\f]*', RubyString(''))
        self._strtxpic = Array([text, STR_DumpFont(font, strfp[4], strfp[6])])
    command_231_str27 = locals().get('command_231') or getattr(_base_Game_Interpreter, 'command_231', None)

    def command_231(self):
        if _ruby_truthy(self._strtxpic != None):
            _aset(self._params, 1, self._strtxpic)
        self._strtxpic = None
        return self.command_231_str27()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Sprite_Picture = globals().get('Sprite_Picture', globals().get('Sprite', _RGSS.Sprite))

class Sprite_Picture(_base_Sprite_Picture):
    update_str27 = locals().get('update') or getattr(_base_Sprite_Picture, 'update', None)

    def update(self):
        if _ruby_truthy(isinstance(self._picture.name(), Array) and self._picture_name != self._picture.name()):
            self._picture_name = self._picture.name()
            if _ruby_truthy(self._picture_name != RubyString('')):
                self.str27_update_2()
        elif _ruby_truthy(self._picture_name != self._picture.name()):
            self._picture_name = self._picture.name()
            if _ruby_truthy(self._picture_name != RubyString('')):
                if not _ruby_truthy(isinstance(self._picture_name, String)):
                    self.bitmap().dispose()
                self.bitmap = Cache.picture(self._picture_name)
        elif True:
            pass
        return self.update_str27()
    update_bitmap_str27 = locals().get('update_bitmap') or getattr(_base_Sprite_Picture, 'update_bitmap', None)

    def update_bitmap(self):
        if not _ruby_truthy(isinstance(self._picture.name(), Array)):
            return self.update_bitmap_str27()

    def str27_update_2(self):
        if _ruby_truthy(self.bitmap() != None and (not isinstance(self._picture_name, String))):
            self.bitmap().dispose()
        f = self._picture_name[1].undump()
        self.bitmap = Bitmap(1, 1)
        self.bitmap().font = f[0]
        size = self.bitmap().text_size(self._picture_name[0])
        if _ruby_truthy(f[0].italic()):
            size.width += len(f[0]) / 4
        size.width += 4
        self.bitmap().dispose()
        self.bitmap = Bitmap(size.width() + 2, size.height() + 2)
        self.bitmap().font = f[0]
        self.bitmap().font().shadow = f[0].shadow()
        if not _ruby_truthy(f[1]):
            return self.bitmap().draw_text(1, 1, size.width(), size.height(), self._picture_name[0])
Sprite_Picture = _reopen_class(Sprite_Picture, _base_Sprite_Picture)
_base_Bitmap = globals().get('Bitmap', RubyObject)

class Bitmap(_base_Bitmap):

    def draw_text_f(self, x, y, width, height, str, align=0, color=Color(64, 32, 128)):
        shadow = self.font().shadow()
        b_color = self.font().color().dup()
        self.font().shadow = False
        self.font().color = color
        self.draw_text(x + 1, y, width, height, str, align)
        self.draw_text(x - 1, y, width, height, str, align)
        self.draw_text(x, y + 1, width, height, str, align)
        self.draw_text(x, y - 1, width, height, str, align)
        self.font().color = b_color
        self.draw_text(x, y, width, height, str, align)
        self.font().shadow = shadow

    def draw_text_f_rect(self, r, str, align=0, color=Color(64, 32, 128)):
        return self.draw_text_f(r.x(), r.y(), r.width(), r.height(), str, (align := 0), color)
Bitmap = _reopen_class(Bitmap, _base_Bitmap)
_base_STR_DumpFont = globals().get('STR_DumpFont', RubyObject)

class STR_DumpFont(_base_STR_DumpFont):

    def __init__(self, font, edge, ed_color):
        self._name = font.name()
        self._size = len(font)
        self._bold = font.bold()
        self._italic = font.italic()
        self._shadow = font.shadow()
        self._edge = edge
        self._ed_color = ed_color.clone()
        self._color = Color(font.color().red(), font.color().green(), font.color().blue(), font.color().alpha())

    def undump(self):
        font = Font(self._name, self._size)
        font.bold = self._bold
        font.italic = self._italic
        font.shadow = self._shadow
        font.color = self._color
        return Array([font, self._edge, self._ed_color])
STR_DumpFont = _reopen_class(STR_DumpFont, _base_STR_DumpFont)