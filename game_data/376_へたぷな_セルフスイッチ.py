# Transpiled by SnakeOil
_base_Game_Interpreter = globals().get('Game_Interpreter', RubyObject)

class Game_Interpreter(_base_Game_Interpreter):

    def adv_switches(self, list, value):
        if _ruby_truthy(isinstance(list, Numeric)):
            list = Array([list])

        def _block_1657(index):
            if _ruby_truthy(index == 0):
                raise NextFromBlock()
            if _ruby_truthy(not list.include_is(index)):
                raise NextFromBlock()
            return _aset(g.game_switches, index, value)
        return g.data_system.switches().each_index(_block_1657)

    def adv_switches_rev(self, list, value):
        if _ruby_truthy(isinstance(list, Numeric)):
            list = Array([list])

        def _block_1658(index):
            if _ruby_truthy(index == 0):
                raise NextFromBlock()
            if _ruby_truthy(list.include_is(index)):
                raise NextFromBlock()
            return _aset(g.game_switches, index, value)
        return g.data_system.switches().each_index(_block_1658)

    def adv_variables(self, list, value):
        if _ruby_truthy(isinstance(list, Numeric)):
            list = Array([list])

        def _block_1659(index):
            if _ruby_truthy(index == 0):
                raise NextFromBlock()
            if _ruby_truthy(not list.include_is(index)):
                raise NextFromBlock()
            return _aset(g.game_variables, index, value)
        return g.data_system.variables().each_index(_block_1659)

    def adv_variables_rev(self, list, value):
        if _ruby_truthy(isinstance(list, Numeric)):
            list = Array([list])

        def _block_1660(index):
            if _ruby_truthy(index == 0):
                raise NextFromBlock()
            if _ruby_truthy(list.include_is(index)):
                raise NextFromBlock()
            return _aset(g.game_variables, index, value)
        return g.data_system.variables().each_index(_block_1660)

    def adv_self_switches(self, map_id, event_id, channel, value):
        if _ruby_truthy(channel == RubyString('all')):
            channel = Array([RubyString('A'), RubyString('B'), RubyString('C'), RubyString('D')])
        elif _ruby_truthy(isinstance(channel, String)):
            channel = Array([channel])
        elif True:
            pass
        if _ruby_truthy(map_id == RubyString('all')):
            map_id = Array([])

            def _block_1661(key):
                map_id += Array([key])
            g.data_mapinfos.each_key(_block_1661)
        elif _ruby_truthy(isinstance(map_id, Numeric)):
            map_id = Array([map_id])
        elif True:
            pass

        def _block_1662(mi):
            if _ruby_truthy(event_id == RubyString('all')):
                event_id2 = Array([])
                map = load_data(sprintf(RubyString('Data/Map%03d.rvdata2'), mi))

                def _block_1663(key):
                    event_id2 += Array([key])
                map.events().each_key(_block_1663)
            elif _ruby_truthy(isinstance(event_id, Numeric)):
                event_id2 = Array([event_id])
            else:
                event_id2 = event_id

            def _block_1664(ei):

                def _block_1665(ch):
                    return _aset(g.game_self_switches, Array([mi, ei, ch]), value)
                return _RGSS.each(channel, _block_1665)
            return _RGSS.each(event_id2, _block_1664)
        return _RGSS.each(map_id, _block_1662)
Game_Interpreter = _reopen_class(Game_Interpreter, _base_Game_Interpreter)