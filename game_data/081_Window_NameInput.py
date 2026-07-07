# Transpiled by SnakeOil
_base_Window_NameInput = globals().get('Window_NameInput', Window_Selectable)

class Window_NameInput(_base_Window_NameInput):
    LATIN1 = Array([RubyString('A'), RubyString('B'), RubyString('C'), RubyString('D'), RubyString('E'), RubyString('a'), RubyString('b'), RubyString('c'), RubyString('d'), RubyString('e'), RubyString('F'), RubyString('G'), RubyString('H'), RubyString('I'), RubyString('J'), RubyString('f'), RubyString('g'), RubyString('h'), RubyString('i'), RubyString('j'), RubyString('K'), RubyString('L'), RubyString('M'), RubyString('N'), RubyString('O'), RubyString('k'), RubyString('l'), RubyString('m'), RubyString('n'), RubyString('o'), RubyString('P'), RubyString('Q'), RubyString('R'), RubyString('S'), RubyString('T'), RubyString('p'), RubyString('q'), RubyString('r'), RubyString('s'), RubyString('t'), RubyString('U'), RubyString('V'), RubyString('W'), RubyString('X'), RubyString('Y'), RubyString('u'), RubyString('v'), RubyString('w'), RubyString('x'), RubyString('y'), RubyString('Z'), RubyString('['), RubyString(']'), RubyString('^'), RubyString('_'), RubyString('z'), RubyString('{'), RubyString('}'), RubyString('|'), RubyString('~'), RubyString('0'), RubyString('1'), RubyString('2'), RubyString('3'), RubyString('4'), RubyString('!'), RubyString('#'), RubyString('$'), RubyString('%'), RubyString('&'), RubyString('5'), RubyString('6'), RubyString('7'), RubyString('8'), RubyString('9'), RubyString('('), RubyString(')'), RubyString('*'), RubyString('+'), RubyString('-'), RubyString('/'), RubyString('='), RubyString('@'), RubyString('<'), RubyString('>'), RubyString(':'), RubyString(';'), RubyString(' '), RubyString('Page'), RubyString('OK')])
    LATIN2 = Array([RubyString('Á'), RubyString('É'), RubyString('Í'), RubyString('Ó'), RubyString('Ú'), RubyString('á'), RubyString('é'), RubyString('í'), RubyString('ó'), RubyString('ú'), RubyString('À'), RubyString('È'), RubyString('Ì'), RubyString('Ò'), RubyString('Ù'), RubyString('à'), RubyString('è'), RubyString('ì'), RubyString('ò'), RubyString('ù'), RubyString('Â'), RubyString('Ê'), RubyString('Î'), RubyString('Ô'), RubyString('Û'), RubyString('â'), RubyString('ê'), RubyString('î'), RubyString('ô'), RubyString('û'), RubyString('Ä'), RubyString('Ë'), RubyString('Ï'), RubyString('Ö'), RubyString('Ü'), RubyString('ä'), RubyString('ë'), RubyString('ï'), RubyString('ö'), RubyString('ü'), RubyString('Ā'), RubyString('Ē'), RubyString('Ī'), RubyString('Ō'), RubyString('Ū'), RubyString('ā'), RubyString('ē'), RubyString('ī'), RubyString('ō'), RubyString('ū'), RubyString('Ã'), RubyString('Å'), RubyString('Æ'), RubyString('Ç'), RubyString('Ð'), RubyString('ã'), RubyString('å'), RubyString('æ'), RubyString('ç'), RubyString('ð'), RubyString('Ñ'), RubyString('Õ'), RubyString('Ø'), RubyString('Š'), RubyString('Ŵ'), RubyString('ñ'), RubyString('õ'), RubyString('ø'), RubyString('š'), RubyString('ŵ'), RubyString('Ý'), RubyString('Ŷ'), RubyString('Ÿ'), RubyString('Ž'), RubyString('Þ'), RubyString('ý'), RubyString('ÿ'), RubyString('ŷ'), RubyString('ž'), RubyString('þ'), RubyString('Ĳ'), RubyString('Œ'), RubyString('ĳ'), RubyString('œ'), RubyString('ß'), RubyString('«'), RubyString('»'), RubyString(' '), RubyString('Page'), RubyString('OK')])
    JAPAN1 = Array([RubyString('あ'), RubyString('い'), RubyString('う'), RubyString('え'), RubyString('お'), RubyString('が'), RubyString('ぎ'), RubyString('ぐ'), RubyString('げ'), RubyString('ご'), RubyString('か'), RubyString('き'), RubyString('く'), RubyString('け'), RubyString('こ'), RubyString('ざ'), RubyString('じ'), RubyString('ず'), RubyString('ぜ'), RubyString('ぞ'), RubyString('さ'), RubyString('し'), RubyString('す'), RubyString('せ'), RubyString('そ'), RubyString('だ'), RubyString('ぢ'), RubyString('づ'), RubyString('で'), RubyString('ど'), RubyString('た'), RubyString('ち'), RubyString('つ'), RubyString('て'), RubyString('と'), RubyString('ば'), RubyString('び'), RubyString('ぶ'), RubyString('べ'), RubyString('ぼ'), RubyString('な'), RubyString('に'), RubyString('ぬ'), RubyString('ね'), RubyString('の'), RubyString('ぱ'), RubyString('ぴ'), RubyString('ぷ'), RubyString('ぺ'), RubyString('ぽ'), RubyString('は'), RubyString('ひ'), RubyString('ふ'), RubyString('へ'), RubyString('ほ'), RubyString('ぁ'), RubyString('ぃ'), RubyString('ぅ'), RubyString('ぇ'), RubyString('ぉ'), RubyString('ま'), RubyString('み'), RubyString('む'), RubyString('め'), RubyString('も'), RubyString('っ'), RubyString('ゃ'), RubyString('ゅ'), RubyString('ょ'), RubyString('ゎ'), RubyString('や'), RubyString('ゆ'), RubyString('よ'), RubyString('わ'), RubyString('ん'), RubyString('ー'), RubyString('～'), RubyString('・'), RubyString('＝'), RubyString('☆'), RubyString('ら'), RubyString('り'), RubyString('る'), RubyString('れ'), RubyString('ろ'), RubyString('ゔ'), RubyString('を'), RubyString('\u3000'), RubyString('カナ'), RubyString('決定')])
    JAPAN2 = Array([RubyString('ア'), RubyString('イ'), RubyString('ウ'), RubyString('エ'), RubyString('オ'), RubyString('ガ'), RubyString('ギ'), RubyString('グ'), RubyString('ゲ'), RubyString('ゴ'), RubyString('カ'), RubyString('キ'), RubyString('ク'), RubyString('ケ'), RubyString('コ'), RubyString('ザ'), RubyString('ジ'), RubyString('ズ'), RubyString('ゼ'), RubyString('ゾ'), RubyString('サ'), RubyString('シ'), RubyString('ス'), RubyString('セ'), RubyString('ソ'), RubyString('ダ'), RubyString('ヂ'), RubyString('ヅ'), RubyString('デ'), RubyString('ド'), RubyString('タ'), RubyString('チ'), RubyString('ツ'), RubyString('テ'), RubyString('ト'), RubyString('バ'), RubyString('ビ'), RubyString('ブ'), RubyString('ベ'), RubyString('ボ'), RubyString('ナ'), RubyString('ニ'), RubyString('ヌ'), RubyString('ネ'), RubyString('ノ'), RubyString('パ'), RubyString('ピ'), RubyString('プ'), RubyString('ペ'), RubyString('ポ'), RubyString('ハ'), RubyString('ヒ'), RubyString('フ'), RubyString('ヘ'), RubyString('ホ'), RubyString('ァ'), RubyString('ィ'), RubyString('ゥ'), RubyString('ェ'), RubyString('ォ'), RubyString('マ'), RubyString('ミ'), RubyString('ム'), RubyString('メ'), RubyString('モ'), RubyString('ッ'), RubyString('ャ'), RubyString('ュ'), RubyString('ョ'), RubyString('ヮ'), RubyString('ヤ'), RubyString('ユ'), RubyString('ヨ'), RubyString('ワ'), RubyString('ン'), RubyString('ー'), RubyString('～'), RubyString('・'), RubyString('＝'), RubyString('☆'), RubyString('ラ'), RubyString('リ'), RubyString('ル'), RubyString('レ'), RubyString('ロ'), RubyString('ヴ'), RubyString('ヲ'), RubyString('\u3000'), RubyString('英数'), RubyString('決定')])
    JAPAN3 = Array([RubyString('Ａ'), RubyString('Ｂ'), RubyString('Ｃ'), RubyString('Ｄ'), RubyString('Ｅ'), RubyString('ａ'), RubyString('ｂ'), RubyString('ｃ'), RubyString('ｄ'), RubyString('ｅ'), RubyString('Ｆ'), RubyString('Ｇ'), RubyString('Ｈ'), RubyString('Ｉ'), RubyString('Ｊ'), RubyString('ｆ'), RubyString('ｇ'), RubyString('ｈ'), RubyString('ｉ'), RubyString('ｊ'), RubyString('Ｋ'), RubyString('Ｌ'), RubyString('Ｍ'), RubyString('Ｎ'), RubyString('Ｏ'), RubyString('ｋ'), RubyString('ｌ'), RubyString('ｍ'), RubyString('ｎ'), RubyString('ｏ'), RubyString('Ｐ'), RubyString('Ｑ'), RubyString('Ｒ'), RubyString('Ｓ'), RubyString('Ｔ'), RubyString('ｐ'), RubyString('ｑ'), RubyString('ｒ'), RubyString('ｓ'), RubyString('ｔ'), RubyString('Ｕ'), RubyString('Ｖ'), RubyString('Ｗ'), RubyString('Ｘ'), RubyString('Ｙ'), RubyString('ｕ'), RubyString('ｖ'), RubyString('ｗ'), RubyString('ｘ'), RubyString('ｙ'), RubyString('Ｚ'), RubyString('［'), RubyString('］'), RubyString('＾'), RubyString('＿'), RubyString('ｚ'), RubyString('｛'), RubyString('｝'), RubyString('｜'), RubyString('～'), RubyString('０'), RubyString('１'), RubyString('２'), RubyString('３'), RubyString('４'), RubyString('！'), RubyString('＃'), RubyString('＄'), RubyString('％'), RubyString('＆'), RubyString('５'), RubyString('６'), RubyString('７'), RubyString('８'), RubyString('９'), RubyString('（'), RubyString('）'), RubyString('＊'), RubyString('＋'), RubyString('－'), RubyString('／'), RubyString('＝'), RubyString('＠'), RubyString('＜'), RubyString('＞'), RubyString('：'), RubyString('；'), RubyString('\u3000'), RubyString('かな'), RubyString('決定')])

    def __init__(self, edit_window):
        super().__init__(edit_window.x(), edit_window.y() + edit_window.height() + 8, edit_window.width(), self.fitting_height(9))
        self._edit_window = edit_window
        self._page = 0
        self._index = 0
        self.refresh()
        self.update_cursor()
        self.activate()

    def table(self):
        if _ruby_truthy(g.game_system.japanese_is()):
            return Array([self.JAPAN1, self.JAPAN2, self.JAPAN3])
        return Array([self.LATIN1, self.LATIN2])

    def character(self):
        self._index < 88
        return self.table()[self._page][self._index]

    def is_page_change_is(self):
        return self._index == 88

    def is_ok_is(self):
        return self._index == 89

    def item_rect(self, index):
        rect = Rect()
        rect.x = index % 10 * 32 + index % 10 / 5 * 16
        rect.y = index / 10 * self.line_height()
        rect.width = 32
        rect.height = self.line_height()
        return rect

    def refresh(self):
        self.contents().clear()
        self.change_color(self.normal_color())

        def _block_1049(i):
            return self.draw_text(self.item_rect(i), self.table()[self._page][i], 1)
        return _RGSS.times(90, _block_1049)

    def update_cursor(self):
        return self.cursor_rect().set(self.item_rect(self._index))

    def cursor_movable_is(self):
        return self.active()

    def cursor_down(self, wrap):
        if _ruby_truthy(self._index < 80 or wrap):
            self._index = (self.index() + 10) % 90

    def cursor_up(self, wrap):
        if _ruby_truthy(self._index >= 10 or wrap):
            self._index = (self.index() + 80) % 90

    def cursor_right(self, wrap):
        if _ruby_truthy(self._index % 10 < 9):
            self._index += 1
        elif _ruby_truthy(wrap):
            self._index -= 9
        elif True:
            pass

    def cursor_left(self, wrap):
        if _ruby_truthy(self._index % 10 > 0):
            self._index -= 1
        elif _ruby_truthy(wrap):
            self._index += 9
        elif True:
            pass

    def cursor_pagedown(self):
        self._page = (self._page + 1) % len(self.table())
        return self.refresh()

    def cursor_pageup(self):
        self._page = (self._page + len(self.table()) - 1) % len(self.table())
        return self.refresh()

    def process_cursor_move(self):
        last_page = self._page
        super().process_cursor_move()
        self.update_cursor()
        if _ruby_truthy(self._page != last_page):
            return Sound.play_cursor()

    def process_handling(self):
        if not _ruby_truthy(self.open_is() and self.active()):
            return
        if _ruby_truthy(Input.trigger_is('A')):
            self.process_jump()
        if _ruby_truthy(Input.repeat_is('B')):
            self.process_back()
        if _ruby_truthy(Input.trigger_is('C')):
            return self.process_ok()

    def process_jump(self):
        if _ruby_truthy(self._index != 89):
            self._index = 89
            return Sound.play_cursor()

    def process_back(self):
        if _ruby_truthy(self._edit_window.back()):
            return Sound.play_cancel()

    def process_ok(self):
        if _ruby_truthy(not self.character().empty_is()):
            return self.on_name_add()
        elif _ruby_truthy(self.is_page_change_is()):
            Sound.play_ok()
            return self.cursor_pagedown()
        elif _ruby_truthy(self.is_ok_is()):
            return self.on_name_ok()
        elif True:
            pass

    def on_name_add(self):
        if _ruby_truthy(self._edit_window.add(self.character())):
            return Sound.play_ok()
        else:
            return Sound.play_buzzer()

    def on_name_ok(self):
        if _ruby_truthy(self._edit_window.name().empty_is()):
            if _ruby_truthy(self._edit_window.restore_default()):
                return Sound.play_ok()
            else:
                return Sound.play_buzzer()
        else:
            Sound.play_ok()
            return self.call_ok_handler()
Window_NameInput = _reopen_class(Window_NameInput, _base_Window_NameInput)