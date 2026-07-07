# Transpiled by SnakeOil
_base_M_SKIP = globals().get('M_SKIP', RubyObject)

class M_SKIP(_base_M_SKIP):
    T_LIMT = False
    SWITID = 0
    AUTOSWITID = 47
    KEY = 'B'
M_SKIP = _reopen_class(M_SKIP, _base_M_SKIP)
_base_Window_Message = globals().get('Window_Message', Window_Base)

class Window_Message(_base_Window_Message):
    update_mb = locals().get('update') or getattr(_base_Window_Message, 'update', None)

    def update(self):
        if _ruby_truthy(self.skip_execute()):
            self._pause_skip = True
            self._show_fast = True
        return self.update_mb()

    def skip_execute(self):
        if _ruby_truthy(g.game_switches[M_SKIP.AUTOSWITID] == True):
            return True
        else:
            if _ruby_truthy(M_SKIP.T_LIMT):
                if not _ruby_truthy(g.TEST or g.BTEST):
                    return False
            if _ruby_truthy(M_SKIP.SWITID != 0):
                if not _ruby_truthy(g.game_switches[M_SKIP.SWITID]):
                    return False
            if not _ruby_truthy(Input.press_is(M_SKIP.KEY)):
                return False
            return True

    def process_input(self):
        if _ruby_truthy(g.game_message.choice_is()):
            return self.input_choice()
        elif _ruby_truthy(g.game_message.num_input_is()):
            return self.input_number()
        elif _ruby_truthy(g.game_message.item_choice_is()):
            return self.input_item()
        elif not _ruby_truthy(self._pause_skip or self.skip_execute()):
            return self.input_pause()

    def input_pause(self):
        self.pause = True
        self.wait(10)
        if _ruby_truthy(M_SKIP.KEY == None):
            while not _ruby_truthy(Input.trigger_is('B') or Input.trigger_is('C')):
                Fiber.yield_()
        elif _ruby_truthy(M_SKIP.T_LIMT == True):
            if _ruby_truthy(g.TEST or g.BTEST):
                while not _ruby_truthy((Input.trigger_is('B') or Input.trigger_is('C')) or Input.press_is(M_SKIP.KEY)):
                    Fiber.yield_()
            else:
                while not _ruby_truthy(Input.trigger_is('B') or Input.trigger_is('C')):
                    Fiber.yield_()
        else:
            while not _ruby_truthy((Input.trigger_is('B') or Input.trigger_is('C')) or Input.press_is(M_SKIP.KEY)):
                Fiber.yield_()
        Input.update()
        self.pause = False
Window_Message = _reopen_class(Window_Message, _base_Window_Message)