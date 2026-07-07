# Transpiled by SnakeOil
_base_Game_Message = globals().get('Game_Message', RubyObject)

class Game_Message(_base_Game_Message):
    attr_reader('texts')
    attr_reader('choices')
    attr_accessor('face_name')
    attr_accessor('face_index')
    attr_accessor('background')
    attr_accessor('position')
    attr_accessor('choice_proc')
    attr_accessor('choice_cancel_type')
    attr_accessor('num_input_variable_id')
    attr_accessor('num_input_digits_max')
    attr_accessor('item_choice_variable_id')
    attr_accessor('scroll_mode')
    attr_accessor('scroll_speed')
    attr_accessor('scroll_no_fast')
    attr_accessor('visible')

    def __init__(self):
        self.clear()
        self._visible = False

    def clear(self):
        self._texts = Array([])
        self._choices = Array([])
        self._face_name = RubyString('')
        self._face_index = 0
        self._background = 0
        self._position = 2
        self._choice_cancel_type = 0
        self._choice_proc = None
        self._num_input_variable_id = 0
        self._num_input_digits_max = 0
        self._item_choice_variable_id = 0
        self._scroll_mode = False
        self._scroll_speed = 2
        self._scroll_no_fast = False

    def add(self, text):
        return self._texts.push(text)

    def has_text_is(self):
        return len(self._texts) > 0

    def choice_is(self):
        return len(self._choices) > 0

    def num_input_is(self):
        return self._num_input_variable_id > 0

    def item_choice_is(self):
        return self._item_choice_variable_id > 0

    def busy_is(self):
        return ((self.has_text_is() or self.choice_is()) or self.num_input_is()) or self.item_choice_is()

    def new_page(self):
        if _ruby_truthy(len(self._texts) > 0):
            self._texts[-1] += RubyString('')

    def all_text(self):

        def _block_845(r, text):
            r += text + RubyString('')
        return self._texts.inject(RubyString(''), _block_845)
Game_Message = _reopen_class(Game_Message, _base_Game_Message)