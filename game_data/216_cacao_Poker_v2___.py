# Transpiled by SnakeOil
_base_CAO = globals().get('CAO', RubyObject)

class CAO(_base_CAO):
    _base_Poker = globals().get('Poker', RubyObject)

    class Poker(_base_Poker):
        IDV_COIN = 43
        DEFAULT_COIN = 1
        BET_RATE = 1
        MAX_BET = 100
        DIVIDEND_COVER = Array([0, 1, 2, 3, 5, 7, 10, 50, 100, 500])
        ADDR_DIVIDEND = True
        VOCAB_HANDS = Array([RubyString('ハイカード'), RubyString('ワンペア'), RubyString('ツーペア'), RubyString('スリーカード'), RubyString('ストレート'), RubyString('フラッシュ'), RubyString('フルハウス'), RubyString('フォーカード'), RubyString('ストレートフラッシュ'), RubyString('ロイヤルフラッシュ')])
        VOCAB_COIN = RubyString('チケット')
        VOCAB_COIN_U = RubyString('枚')
        VOCAB_BET = RubyString('賭ける枚数決めてください。')
        VOCAB_WIN = RubyString('おめでとうございます。 C[14]%sC[0] チケットを獲得しました。')
        VOCAB_LOSE = RubyString('残念でした。獲得チケットは C[14]%sC[0] 枚です。')
        VOCAB_HELP = RubyString('Ａボタン : ゲームの説明')
        MANUAL_LINE = 11
        TEXT_MANUAL = ''
        SOUND_START = RubyString('Flash2')
        SOUND_WIN = RubyString('Applause1')
        SOUND_LOSE = RubyString('Scream')
        SOUND_BET = RubyString('Shop')
        SOUND_COIN = RubyString('Coin')
        SOUND_DEAL = RubyString('Book2')
        SOUND_SLOUGH = RubyString('Book2')
        SOUND_REVERSE = RubyString('Book1')
        SOUND_CHANGE = RubyString('Book2')
    Poker = _reopen_class(Poker, _base_Poker)
CAO = _reopen_class(CAO, _base_CAO)

@_classmethod
def coin(self):
    return g.game_variables[CAO.Poker.IDV_COIN]

@_classmethod
def gain_coin(self, amount):
    g.game_variables[CAO.Poker.IDV_COIN] += amount
    if _ruby_truthy(self.coin() < 0):
        return _aset(g.game_variables, CAO.Poker.IDV_COIN, 0)
_base_Sound = globals().get('Sound', RubyObject)

class Sound(_base_Sound):

    @_classmethod
    def define_poker_sound(self, method_name, file_name):
        if _ruby_truthy(file_name.empty_is()):
            return instance_eval(RubyString(f'\r\n        def {method_name}\r\n        end\r\n      '))
        else:
            return instance_eval(RubyString(f'\r\n        @{method_name} = RPG::SE.new(file_name, 80)\r\n        def {method_name}\r\n          @{method_name}.play\r\n        end\r\n      '))
    define_poker_sound('play_poker_start', CAO.Poker.SOUND_START)
    define_poker_sound('play_poker_win', CAO.Poker.SOUND_WIN)
    define_poker_sound('play_poker_lose', CAO.Poker.SOUND_LOSE)
    define_poker_sound('play_poker_bet', CAO.Poker.SOUND_BET)
    define_poker_sound('play_poker_coin', CAO.Poker.SOUND_COIN)
    define_poker_sound('play_poker_deal', CAO.Poker.SOUND_DEAL)
    define_poker_sound('play_poker_slough', CAO.Poker.SOUND_SLOUGH)
    define_poker_sound('play_poker_reverse', CAO.Poker.SOUND_REVERSE)
    define_poker_sound('play_poker_change', CAO.Poker.SOUND_CHANGE)
Sound = _reopen_class(Sound, _base_Sound)
_base_CAO__Poker__Trump = globals().get('CAO__Poker__Trump', RubyObject)

class CAO__Poker__Trump(_base_CAO__Poker__Trump):
    SUIT_SPADES = 0
    SUIT_HEARTS = 1
    SUIT_DIAMONDS = 2
    SUIT_CLUBS = 3
    attr_reader('suit')
    attr_reader('number')

    def __init__(self, suit, number):
        self._suit = suit
        self._number = number

    def id(self):
        return 100 * self._suit + self._number

    def inspect(self):
        return sprintf(RubyString('%s%02d'), RubyString('????')[self._suit], self._number)
CAO__Poker__Trump = _reopen_class(CAO__Poker__Trump, _base_CAO__Poker__Trump)
_register_scoped(['CAO', 'Poker', 'Trump'], CAO__Poker__Trump)
_base_CAO__Poker__Hand = globals().get('CAO__Poker__Hand', RubyObject)

class CAO__Poker__Hand(_base_CAO__Poker__Hand):
    cls_deck = Array(13 * 4, lambda i: CAO.Poker.Trump(i / 13, i % 13 + 1))
    attr_reader('hand')
    attr_reader('stock')

    def __init__(self):
        self._stock = self.cls_deck.shuffle()
        self._hand = self._stock.pop(5)

    def change(self, index):
        return _aset(self._hand, index, self._stock.pop())

    def __getitem__(self, index):
        return self._hand[index]

    def each(self, _yield_block=None):

        def _block_1227(card):
            return _yield_block(card)
        return _RGSS.each(self._hand, _block_1227)

    def sort_bang(self):

        def _block_1228(a, b):
            return a.number() + b.number()
        return self._hand.sort_bang(_block_1228)

    def final(self):
        self.sort_bang()
        royal = self._royal_is()
        straight = self._straight_is()
        flush = self._flush_is()
        pairs = self._pairs()
        pair_max = pairs.max()
        pair_min = pairs.min()
        pair_cnt = pairs.count(pair_max)
        if _ruby_truthy(royal and flush):
            return 9
        if _ruby_truthy(straight and flush):
            return 8
        if _ruby_truthy(pair_max == 4):
            return 7
        if _ruby_truthy(pair_max == 3 and pair_min == 2):
            return 6
        if _ruby_truthy(flush):
            return 5
        if _ruby_truthy(straight):
            return 4
        if _ruby_truthy(pair_max == 3 and pair_min == 1):
            return 3
        if _ruby_truthy(pair_max == 2 and pair_cnt == 4):
            return 2
        if _ruby_truthy(pair_max == 2):
            return 1
        return 0

    def _royal_is(self):
        return self._hand.map() == Array([1, 10, 11, 12, 13])

    def _straight_is(self):
        if _ruby_truthy(self._royal_is()):
            return True

        def _block_1229(card, i):
            if _ruby_truthy(card.number() - self._hand[0].number() != i):
                return False
        self._hand.each_with_index(_block_1229)
        return True

    def _flush_is(self):
        return self._hand.all_is()

    def _pairs(self):
        return self._hand.map()
    protected('_royal?', '_straight?', '_flush?', '_pairs')
CAO__Poker__Hand = _reopen_class(CAO__Poker__Hand, _base_CAO__Poker__Hand)
_register_scoped(['CAO', 'Poker', 'Hand'], CAO__Poker__Hand)
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def start_poker(self):
        SceneManager.call(Scene_Poker)
        return Fiber.yield_()
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)
_base_Window_PokerHands = globals().get('Window_PokerHands', Window_Base)

class Window_PokerHands(_base_Window_PokerHands):
    attr_reader('index')

    def __init__(self):
        super().__init__(0, 0, Graphics.width(), self.fitting_height(5))
        self.clear()

    def clear(self):
        self._index = -1
        self._coin = 0
        return self.refresh()

    def refresh(self):
        self.contents().clear()
        return self.draw_all_items()

    def draw_all_items(self):

        def _block_1230(i):
            return self.draw_item(i)
        return _RGSS.times(10, _block_1230)

    def draw_item(self, index):
        self.change_color(self.text_color(18) if _ruby_truthy(self._index == index) else self.normal_color())
        rect = Rect(0, 0, self.item_width(), self.line_height())
        rect.x = index / 5 * (rect.width() + self.space())
        rect.y = index % 5 * rect.height()
        self.draw_text(rect, CAO.Poker.VOCAB_HANDS[index])
        return self.draw_text(rect, self.prize_s(index), 2)

    def item_width(self):
        return (self.contents_width() - self.space()) / 2

    def space(self):
        return 16

    def prize(self, index=None):
        return Integer(self._coin * CAO.Poker.DIVIDEND_COVER[index or self._index])

    def prize_s(self, index):
        if _ruby_truthy(self._coin == 0):
            return RubyString(f'x{CAO.Poker.DIVIDEND_COVER[index]}')
        else:
            value = String(self.prize(index))
            if _ruby_truthy(CAO.Poker.ADDR_DIVIDEND and len(value) > 4):
                value.sub_bang('000$', RubyString('K'))
            return value

    def set_coin(self, value):
        self._coin = value
        return self.refresh()

    def set_index(self, index):
        self._index = index
        return self.refresh()
Window_PokerHands = _reopen_class(Window_PokerHands, _base_Window_PokerHands)
_base_Window_Base = globals().get('Window_Base', RubyObject)

class Window_Base(_base_Window_Base):

    def draw_poker_coin(self, x, y, width, value, text=RubyString(''), enabled=True):
        self.change_color(self.system_color())
        if not _ruby_truthy(text.empty_is()):
            self.draw_text(x, y, width, self.line_height(), text)
        self.draw_text(x, y, width, self.line_height(), CAO.Poker.VOCAB_COIN_U, 2)
        self.change_color(self.normal_color(), enabled)
        cx = self.text_size(CAO.Poker.VOCAB_COIN_U).width()
        return self.draw_text(x, y, width - cx - 2, self.line_height(), value, 2)
Window_Base = _reopen_class(Window_Base, _base_Window_Base)
_base_Window_PokerCoin = globals().get('Window_PokerCoin', Window_Base)

class Window_PokerCoin(_base_Window_PokerCoin):
    WIDTH = Graphics.width() / 8 * 3

    def __init__(self):
        super().__init__(0, 0, self.WIDTH, self.fitting_height(1))
        self.refresh()

    def refresh(self):
        self.contents().clear()
        return self.draw_poker_coin(0, 0, self.contents_width(), CAO.Poker.coin(), CAO.Poker.VOCAB_COIN)
Window_PokerCoin = _reopen_class(Window_PokerCoin, _base_Window_PokerCoin)
_base_Window_PokerBet = globals().get('Window_PokerBet', Window_Base)

class Window_PokerBet(_base_Window_PokerBet):
    attr_reader('number')

    def __init__(self):
        super().__init__(0, 0, 272, self.fitting_height(2))
        self.viewport = self.viewport()
        self._digits_max = CAO.Poker.MAX_BET % 10 + 1
        self.openness = 0
        self.deactivate()
        self.reset()

    def reset(self):
        self._count = 0
        self._number = CAO.Poker.DEFAULT_COIN
        return self.refresh()

    def enable_is(self):
        return self._number <= CAO.Poker.coin()

    def refresh(self):
        self.contents().clear()
        self.change_color(self.normal_color())
        self.draw_text(0, 0, self.contents_width(), self.line_height(), CAO.Poker.VOCAB_BET, 1)
        return self.draw_poker_coin(0, self.line_height(), self.contents_width(), sprintf(RubyString('%0*d'), self._digits_max, self._number), RubyString(''), self.enable_is())

    def update(self):
        super().update()
        self.process_digit_change()
        return self.process_handling()

    def process_digit_change(self):
        if not _ruby_truthy(self.open_is() and self.active()):
            return
        if _ruby_truthy(((Input.repeat_is('UP') or Input.repeat_is('DOWN')) or Input.repeat_is('LEFT')) or Input.repeat_is('RIGHT')):
            last_number = self._number
            if _ruby_truthy(self._count < 3):
                self._count += 1
                if _ruby_truthy(Input.repeat_is('UP') or Input.repeat_is('LEFT')):
                    self._number += CAO.Poker.BET_RATE
                if _ruby_truthy(Input.repeat_is('DOWN') or Input.repeat_is('RIGHT')):
                    self._number -= CAO.Poker.BET_RATE
            else:
                if _ruby_truthy(Input.repeat_is('UP') or Input.repeat_is('LEFT')):
                    self._number += CAO.Poker.BET_RATE * 10
                if _ruby_truthy(Input.repeat_is('DOWN') or Input.repeat_is('RIGHT')):
                    self._number -= CAO.Poker.BET_RATE * 10
            if _ruby_truthy(self._number < CAO.Poker.BET_RATE):
                self._number = CAO.Poker.BET_RATE
            if _ruby_truthy(CAO.Poker.MAX_BET < self._number):
                self._number = CAO.Poker.MAX_BET
            if _ruby_truthy(self._number != last_number):
                Sound.play_poker_coin()
                return self.refresh()
        else:
            self._count = 0

    def process_handling(self):
        if not _ruby_truthy(self.open_is() and self.active()):
            return
        if _ruby_truthy(Input.trigger_is('C')):
            return self.process_ok()
        if _ruby_truthy(Input.trigger_is('B')):
            return self.process_cancel()

    def process_ok(self):
        if _ruby_truthy(self.enable_is()):
            Sound.play_poker_bet()
            self.deactivate()
            self.close()
            return self._ok_handler.call()
        else:
            return Sound.play_buzzer()

    def process_cancel(self):
        Sound.play_cancel()
        return self._cancel_handler.call()

    def set_ok_handler(self, method):
        self._ok_handler = method

    def set_cancel_handler(self, method):
        self._cancel_handler = method
Window_PokerBet = _reopen_class(Window_PokerBet, _base_Window_PokerBet)
_base_Window_PokerMessage = globals().get('Window_PokerMessage', Window_Base)

class Window_PokerMessage(_base_Window_PokerMessage):

    def __init__(self):
        super().__init__(0, 0, 320, self.fitting_height(2))
        self.openness = 0
        self.deactivate()

    def update(self):
        super().update()
        return self.process_handling()

    def process_handling(self):
        if not _ruby_truthy(self.active()):
            return
        if _ruby_truthy(Input.trigger_is('C')):
            return self.process_ok()
        if _ruby_truthy(Input.trigger_is('B')):
            return self.process_cancel()

    def process_ok(self):
        Sound.play_poker_slough()
        self.deactivate()
        self.close()
        self._handler.call()
        return Input.update()

    def process_cancel(self):
        return self.process_ok()

    def set_ok_handler(self, method):
        self._handler = method

    def set_cancel_handler(self, method):
        self._handler = method

    def set_text(self, text):
        if _ruby_truthy(text != self._text):
            self._text = text
            return self.refresh()

    def clear(self):
        return self.set_text(RubyString(''))

    def refresh(self):
        self.contents().clear()
        return self.draw_text_ex(4, 0, self._text)
Window_PokerMessage = _reopen_class(Window_PokerMessage, _base_Window_PokerMessage)
_base_Window_PokerHelp = globals().get('Window_PokerHelp', Window_Base)

class Window_PokerHelp(_base_Window_PokerHelp):

    def __init__(self):
        super().__init__(0, 0, Graphics.width() - Window_PokerCoin.WIDTH, self.fitting_height(1))
        self.refresh()

    def refresh(self):
        self.contents().clear()
        return self.draw_text(0, 0, self.contents_width(), self.contents_height(), CAO.Poker.VOCAB_HELP)
Window_PokerHelp = _reopen_class(Window_PokerHelp, _base_Window_PokerHelp)
_base_Window_PokerManual = globals().get('Window_PokerManual', Window_Base)

class Window_PokerManual(_base_Window_PokerManual):

    def __init__(self):
        bitmap = Bitmap(Graphics.width(), Graphics.height())
        bitmap.fill_rect(bitmap.rect(), Color(0, 0, 0, 160))
        self._background = Sprite()
        self._background.bitmap = bitmap
        self._background.visible = False
        super().__init__(0, 0, 424, self.fitting_height(CAO.Poker.MANUAL_LINE))
        self.openness = 0
        self._background.z = self.z()
        self.deactivate()
        self.refresh()

    def dispose(self):
        self._background.bitmap().dispose()
        self._background.dispose()
        return super().dispose()

    def refresh(self):
        self.contents().clear()
        return self.draw_text_ex(0, 0, CAO.Poker.TEXT_MANUAL)

    def update(self):
        super().update()
        self._background.visible = not self.close_is()
        if _ruby_truthy(self.open_is() and (Input.trigger_is('A') or Input.trigger_is('B'))):
            Sound.play_cancel()
            return self._close_handler.call()
        elif _ruby_truthy(self.close_is() and Input.trigger_is('A')):
            Sound.play_ok()
            return self._open_handler.call()
        elif True:
            pass

    def set_open_handler(self, method):
        self._open_handler = method

    def set_close_handler(self, method):
        self._close_handler = method

    def set_viewport(self, value):
        self._background.viewport = value
        return super().set_viewport(value)
Window_PokerManual = _reopen_class(Window_PokerManual, _base_Window_PokerManual)
_base_Sprite_PokerTrump = globals().get('Sprite_PokerTrump', globals().get('Sprite', _RGSS.Sprite))

class Sprite_PokerTrump(_base_Sprite_PokerTrump):
    CARD_WIDTH = Cache.system(RubyString('PokerTrump')).width() / 14
    CARD_HEIGHT = Cache.system(RubyString('PokerTrump')).height() / 4
    attr_reader('wait_count')

    def __init__(self, x, y, viewport):
        self._pos_x = x
        self._pos_y = y
        super().__init__(viewport)
        self.x = x
        self.y = y
        self.opacity = 0
        self.create_backface()
        self.centering_origin()
        self.init_instance_variables()
        self.hide()

    def dispose(self):
        if _ruby_truthy(self._trump_bitmap):
            self._trump_bitmap.dispose()
        return super().dispose()

    def create_backface(self):
        self._backface = Bitmap(self.CARD_WIDTH, self.CARD_HEIGHT)
        self._backface.blt(0, 0, Cache.system(RubyString('PokerTrump')), Rect(self.CARD_WIDTH * 13, self.CARD_HEIGHT * 0, self.CARD_WIDTH, self.CARD_HEIGHT))
        self.bitmap = self._backface

    def init_instance_variables(self):
        self._trump = None
        self._opening = self._closing = False
        self._openness = 100
        self._wait_count = 0
        self._target_bitmap = None
        self._target_x = self.x()
        self._target_y = self.y()
        self._target_opacity = self.opacity()
        self._speed_x = 0.0
        self._speed_y = 0.0
        self._speed_opacity = 0.0

    def centering_origin(self):
        self.ox = self.CARD_WIDTH / 2
        self.oy = self.CARD_HEIGHT / 2

    def update(self):
        super().update()
        if _ruby_truthy(self._wait_count > 0):
            self._wait_count -= 1
        else:
            self.update_reverse()
            return self.update_position()

    def update_deal_sound(self):
        if _ruby_truthy(self._start_deal):
            Sound.play_poker_deal()
            self._start_deal = False

    def update_reverse(self):
        if _ruby_truthy(self.x() != self._target_x):
            return
        if _ruby_truthy(self.y() != self._target_y):
            return
        if _ruby_truthy(self.opacity() != self._target_opacity):
            return
        if _ruby_truthy(self._closing):
            self._openness -= 20
            if _ruby_truthy(self._openness <= 0):
                self.bitmap = self._target_bitmap
                self._openness = 0
                self._closing = False
            self.zoom_x = self._openness / 100.0
        elif _ruby_truthy(self._openning):
            self._openness += 20
            if _ruby_truthy(self._openness >= 100):
                self._openness = 100
                self._openning = False
            self.zoom_x = self._openness / 100.0
        elif True:
            pass

    def update_position(self):
        if _ruby_truthy(self._openness != 0 and self._openness != 100):
            return
        if _ruby_truthy(self.x() != self._target_x):
            self._x += self._speed_x
            self.x = self._x
            if _ruby_truthy(self._speed_x < 0):
                if _ruby_truthy(self.x() < self._target_x):
                    self.x = self._target_x
            elif _ruby_truthy(self.x() > self._target_x):
                self.x = self._target_x
        if _ruby_truthy(self.y() != self._target_y):
            self._y += self._speed_y
            self.y = self._y
            if _ruby_truthy(self._speed_y < 0):
                if _ruby_truthy(self.y() < self._target_y):
                    self.y = self._target_y
            elif _ruby_truthy(self.y() > self._target_y):
                self.y = self._target_y
        if _ruby_truthy(self.opacity() != self._target_opacity):
            self._opacity += self._speed_opacity
            self.opacity = self._opacity

    def open(self, wait=-1):
        if not _ruby_truthy(wait < 0):
            self.wait = wait
        self._target_bitmap = self._trump_bitmap
        return self.reverse_motion()

    def close(self):
        self._target_bitmap = self._backface
        return self.reverse_motion()

    def reverse(self):
        self.front_is()
        self.close()
        return self.open()

    def reverse_motion(self):
        self._openness = 100
        self._closing = True
        self._openning = True

    def deal(self):
        self._start_deal = True
        self.bitmap = self._backface
        self.x = self._pos_x - 4
        self.y = self._pos_y - 4
        self._target_x = self._pos_x
        self._target_y = self._pos_y
        self._target_opacity = 255
        return self.calc_speed(10)

    def slough(self):
        self._target_x = self.x()
        self._target_y = self.y() - 20
        self._target_opacity = 0
        return self.calc_speed(10)

    def calc_speed(self, frame):
        self._x = self.x()
        self._y = self.y()
        self._opacity = self.opacity()
        self._speed_x = (self._target_x - self.x()) / float(frame)
        self._speed_y = (self._target_y - self.y()) / float(frame)
        self._speed_opacity = (self._target_opacity - self.opacity()) / float(frame)

    def show(self):
        self.opacity = 255

    def hide(self):
        self.opacity = 0

    def in_motion_is(self):
        if _ruby_truthy(self.reversing_is()):
            return True
        if _ruby_truthy(self.moving_is()):
            return True
        return False

    def reversing_is(self):
        return self._closing or self._openning

    def moving_is(self):
        if _ruby_truthy(self.x() != self._target_x):
            return True
        if _ruby_truthy(self.y() != self._target_y):
            return True
        if _ruby_truthy(self.opacity() != self._target_opacity):
            return True
        return False

    def wait_is(self):
        return self._wait_count != 0

    def front_is(self):
        return self.bitmap() != self._backface

    def set_trump(self, trump):
        if _ruby_truthy(self._trump == trump):
            return
        self._trump = trump
        if _ruby_truthy(self._trump_bitmap):
            self._trump_bitmap.dispose()
        self._trump_bitmap = Bitmap(self.CARD_WIDTH, self.CARD_HEIGHT)
        rect = Rect(0, 0, self.CARD_WIDTH, self.CARD_HEIGHT)
        rect.x = self.CARD_WIDTH * (trump.number() - 1)
        rect.y = self.CARD_HEIGHT * trump.suit()
        return self._trump_bitmap.blt(0, 0, Cache.system(RubyString('PokerTrump')), rect)

    def set_wait(self, value):
        self._wait_count = value

    def select(self):
        self.oy = self.CARD_HEIGHT / 2 + 8

    def unselect(self):
        self.oy = self.CARD_HEIGHT / 2
    protected('ox=', 'oy=', 'zoom_x=', 'zoom_y=')
Sprite_PokerTrump = _reopen_class(Sprite_PokerTrump, _base_Sprite_PokerTrump)
_base_Spriteset_PokerTrump = globals().get('Spriteset_PokerTrump', RubyObject)

class Spriteset_PokerTrump(_base_Spriteset_PokerTrump):
    CARD_MAX = 5
    WAIT_TIME = 8
    attr_reader('index')
    attr_reader('active')

    def __init__(self, viewport):
        self._wait_count = -1
        self._viewport = viewport
        self._viewport.z = 50
        cw = self._viewport.rect().width() / self.CARD_MAX
        sx = self._viewport.rect().width() / 2 - cw * 2
        sy = self._viewport.rect().height() / 2
        self._card_sprites = Array(self.CARD_MAX, lambda i: Sprite_PokerTrump(sx + cw * i, sy, self._viewport))
        self.clear_handler()
        self.unselect()
        self.deactivate()

    def dispose(self):
        self._viewport.dispose()

        def _block_1231(sp):
            return sp.dispose()
        return _RGSS.each(self._card_sprites, _block_1231)

    def update(self):
        self._viewport.update()

        def _block_1232(sp):
            return sp.update()
        _RGSS.each(self._card_sprites, _block_1232)
        self.update_timer()
        self.update_cursor()
        if _ruby_truthy(self.active()):
            if _ruby_truthy(Input.trigger_is('C')):
                self.process_ok()
            if _ruby_truthy(Input.trigger_is('B')):
                self.process_cancel()
            if _ruby_truthy(Input.repeat_is('RIGHT') or Input.repeat_is('UP')):
                self.cursor_right(Input.trigger_is('RIGHT'))
            if _ruby_truthy(Input.repeat_is('LEFT') or Input.repeat_is('DOWN')):
                return self.cursor_left(Input.trigger_is('LEFT'))

    def deal(self, hand):
        Sound.play_poker_deal()

        def _block_1233(i):
            self._card_sprites[i].trump = hand[i]
            self._card_sprites[i].wait = self.WAIT_TIME * i
            return self._card_sprites[i].deal()
        return _RGSS.times(self.CARD_MAX, _block_1233)

    def slough(self):

        def _block_1234(sp):
            return sp.slough()
        return _RGSS.each(self._card_sprites, _block_1234)

    def open(self, hand=None):
        if _ruby_truthy(hand):

            def _block_1235(i):
                self._card_sprites[i].trump = hand[i]
            _RGSS.times(self.CARD_MAX, _block_1235)
            list = self._card_sprites.select()
        else:
            list = self._card_sprites

        def _block_1236(sp, i):
            return sp.open(self.WAIT_TIME * i)
        list.each_with_index(_block_1236)
        return self

    def reversed_indexes(self):
        result = Array([])

        def _block_1237(sp, i):
            if not _ruby_truthy(sp.front_is()):
                return result << i
        self._card_sprites.each_with_index(_block_1237)
        return result

    def activate(self):
        self._active = True
        return self

    def deactivate(self):
        self._active = False
        return self

    def select(self, index):
        self._index = index
        return self.update_cursor()

    def unselect(self):
        self._index = -1
        return self.update_cursor()

    def clear_handler(self):
        self._handler = Hash({})

    def set_handler(self, symbol, method):
        return _aset(self._handler, symbol, method)

    def handle_is(self, symbol):
        return self._handler.include_is(symbol)

    def call_handler(self, symbol):
        if _ruby_truthy(self.handle_is(symbol)):
            return self._handler[symbol].call()

    def update_cursor(self):

        def _block_1238(sp):
            return sp.unselect()
        _RGSS.each(self._card_sprites, _block_1238)
        if not _ruby_truthy(self._index < 0):
            return self._card_sprites[self._index].select()

    def cursor_movable_is(self):
        return self.active()

    def cursor_right(self, wrap=False):
        if _ruby_truthy(self.index() < self.CARD_MAX - 1 or wrap):
            Sound.play_cursor()
            return self.select((self.index() + 1) % self.CARD_MAX)

    def cursor_left(self, wrap=False):
        if _ruby_truthy(self.index() > 0 or wrap):
            Sound.play_cursor()
            return self.select((self.index() - 1 + self.CARD_MAX) % self.CARD_MAX)

    def current_card(self):
        return None if _ruby_truthy(self._index < 0) else self._card_sprites[self._index]

    def process_ok(self):
        Sound.play_poker_reverse()
        Input.update()
        if not _ruby_truthy(self._index < 0):
            return self._card_sprites[self._index].reverse()

    def process_cancel(self):
        Sound.play_poker_change()
        Input.update()
        self.deactivate()
        return self.call_handler('cancel')

    def wait_count(self):
        return self._card_sprites.max_by().wait_count()

    def viewport(self):
        return self._viewport.rect()

    def update_timer(self):
        if _ruby_truthy(self._wait_count < 0):
            return
        if _ruby_truthy(self._card_sprites.any_is()):
            return
        self._wait_count -= 1
        if _ruby_truthy(self._wait_count < 0 and self._deferred):
            return self._deferred.call()

    def wait(self, duration, method=None):
        self._wait_count = duration
        self._deferred = method

    def waiting_is(self):
        return self._wait_count >= 0
Spriteset_PokerTrump = _reopen_class(Spriteset_PokerTrump, _base_Spriteset_PokerTrump)
_base_Scene_Poker = globals().get('Scene_Poker', Scene_MenuBase)

class Scene_Poker(_base_Scene_Poker):

    def start(self):
        super().start()
        self.create_hands_window()
        self.create_help_window()
        self.create_gold_window()
        self.create_card_sprite()
        self.create_info_windows()
        return self.start_game()

    def create_hands_window(self):
        self._hands_window = Window_PokerHands()
        self._hands_window.x = (Graphics.width() - self._hands_window.width()) / 2
        self._hands_window.y = 32

    def create_help_window(self):
        self._help_window = Window_PokerHelp()
        self._help_window.y = Graphics.height() - self._help_window.height()

    def create_gold_window(self):
        self._coin_window = Window_PokerCoin()
        self._coin_window.x = Graphics.width() - self._coin_window.width()
        self._coin_window.y = Graphics.height() - self._coin_window.height()

    def create_card_sprite(self):
        viewport = Viewport()
        viewport.rect().y = self._hands_window.y() + self._hands_window.height()
        viewport.rect().height -= viewport.rect().y() + self._help_window.height()
        self._spriteset = Spriteset_PokerTrump(viewport)
        return self._spriteset.set_handler('cancel', self.method('change_card'))

    def create_info_windows(self):
        self._info_viewport = Viewport()
        self._info_viewport.z = 100
        self.create_bet_window()
        self.create_message_window()
        return self.create_manual_window()

    def create_bet_window(self):
        self._bet_window = Window_PokerBet()
        self._bet_window.viewport = self._info_viewport
        self._bet_window.x = (self._info_viewport.rect().width() - self._bet_window.width()) / 2
        self._bet_window.y = (self._info_viewport.rect().height() - self._bet_window.height()) / 2
        self._bet_window.y = self._spriteset.viewport().y() + 16
        self._bet_window.set_ok_handler(self.method('on_bet_ok'))
        return self._bet_window.set_cancel_handler(self.method('return_scene'))

    def create_message_window(self):
        self._message_window = Window_PokerMessage()
        self._message_window.viewport = self._info_viewport
        self._message_window.x = (self._info_viewport.rect().width() - self._message_window.width()) / 2
        self._message_window.y = (self._info_viewport.rect().height() - self._message_window.height()) / 2
        self._message_window.y = self._spriteset.viewport().y() + 16

    def create_manual_window(self):
        self._manual_window = Window_PokerManual()
        self._manual_window.viewport = self._info_viewport
        self._manual_window.x = (self._info_viewport.rect().width() - self._manual_window.width()) / 2
        self._manual_window.y = (self._info_viewport.rect().height() - self._manual_window.height()) / 2
        self._manual_window.open_handler = proc
        self._manual_window.close_handler = proc

    def terminate(self):
        super().terminate()
        self._info_viewport.dispose()
        return self._spriteset.dispose()

    def update(self):
        super().update()
        if _ruby_truthy(self._manual_window.close_is()):
            return self._spriteset.update()

    def update_all_windows(self):
        if _ruby_truthy(self._manual_window.close_is()):
            return super().update_all_windows()
        else:
            return self._manual_window.update()

    def start_game(self):
        self._hands_window.clear()
        self._hand = CAO.Poker.Hand()
        self._spriteset.deal(self._hand)
        return self._spriteset.wait(0, self.method('start_bet'))

    def end_game(self):
        self._spriteset.slough()
        return self._spriteset.wait(10, self.method('start_game'))

    def start_bet(self):
        self._bet_window.refresh()
        return self._bet_window.open().activate()

    def start_select(self):
        Sound.play_poker_start()
        self._spriteset.select(0)
        return self._spriteset.activate()

    def show_mes_win(self):
        Sound.play_poker_win()
        CAO.Poker.gain_coin(self._hands_window.prize())
        self._coin_window.refresh()
        self._message_window.set_text(CAO.Poker.VOCAB_WIN % self._hands_window.prize())
        return self._message_window.open().activate()

    def show_mes_lose(self):
        Sound.play_poker_lose()
        self._message_window.set_text(CAO.Poker.VOCAB_LOSE % self._hands_window.prize())
        return self._message_window.open().activate()

    def on_bet_ok(self):
        CAO.Poker.gain_coin(-self._bet_window.number())
        self._coin_window.refresh()
        self._hands_window.coin = self._bet_window.number()
        self._bet_window.close()
        self._spriteset.open()
        return self._spriteset.wait(0, self.method('start_select'))

    def on_mes_change_ok(self):
        return self.start_select()

    def on_mes_win_ok(self):
        return self.end_game()

    def on_mes_lose_ok(self):
        return self.end_game()

    def change_card(self):
        self._spriteset.unselect()

        def _block_1239(index):
            return self._hand.change(index)
        _RGSS.each(self._spriteset.reversed_indexes(), _block_1239)
        self._spriteset.open(self._hand)
        self._hands_window.index = self._hand.final()
        if _ruby_truthy(self._bet_window.number() <= self._hands_window.prize()):
            self._message_window.set_ok_handler(self.method('on_mes_win_ok'))
            self._message_window.set_cancel_handler(self.method('on_mes_win_ok'))
            return self._spriteset.wait(0, self.method('show_mes_win'))
        else:
            self._message_window.set_ok_handler(self.method('on_mes_lose_ok'))
            self._message_window.set_cancel_handler(self.method('on_mes_lose_ok'))
            return self._spriteset.wait(0, self.method('show_mes_lose'))
Scene_Poker = _reopen_class(Scene_Poker, _base_Scene_Poker)