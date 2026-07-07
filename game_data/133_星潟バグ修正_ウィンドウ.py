# Transpiled by SnakeOil
_base_Window_ChoiceList = globals().get('Window_ChoiceList', Window_Command)

class Window_ChoiceList(_base_Window_ChoiceList):

    def max_choice_width(self):
        data = Array([])

        def _block_1101(text, i):
            if _ruby_truthy(text.empty_is()):
                data.push(0)
            ic_number = 0
            self.reset_font_settings()
            text = self.convert_escape_characters(text)

            def _block_1102():
                ic_number += 1
            text.gsub_bang('\\\\eI\\\\[(\\\\d+)\\\\]', _block_1102)

            def _block_1103():
                pass
            text.gsub_bang('\\\\eC\\\\[(\\\\d+)\\\\]', _block_1103)
            return data.push(self.contents().text_size(text).width() + 24 * ic_number)
        g.game_message.choices().each_with_index(_block_1101)
        return data.max()
Window_ChoiceList = _reopen_class(Window_ChoiceList, _base_Window_ChoiceList)