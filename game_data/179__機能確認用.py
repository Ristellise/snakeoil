# Transpiled by SnakeOil
_base_ATB_TEST = globals().get('ATB_TEST', RubyObject)

class ATB_TEST(_base_ATB_TEST):
    ENCOUNT = False
ATB_TEST = _reopen_class(ATB_TEST, _base_ATB_TEST)
if _ruby_truthy(ATB_TEST.ENCOUNT):
    print(RubyString('ＡＴＢのテスト機能\u3000「※機能確認用」を使用しています'))
    print(RubyString('ゲームに支障が出るので、実際の製作時は設定を false にして無効にしてください'))
    print(RubyString('サイドビュー併用の場合は、逃走時に正常な動作をしないので無効にしてください'))
    print(RubyString(''))
    _base_BattleManager = globals().get('BattleManager', RubyObject)

    class BattleManager(_base_BattleManager):

        @_classmethod
        def on_encounter(self):
            self._preemptive = False
            self._surprise = False
            if g.game_variables[1] == 1:
                self._preemptive = True
            elif g.game_variables[1] == -1:
                self._surprise = True

        @_classmethod
        def process_escape(self):
            if _ruby_truthy(ATB.sideview_is()):
                text = RubyString('サイドビューと「※機能確認用」が競合して動作がおかしくなっています')
                text += RubyString('スクリプトの「※機能確認用」の設定を無効にしてください')
                msgbox(text)
            g.game_message.add(sprintf(Vocab.EscapeStart, g.game_party.name()))
            success = True if _ruby_truthy(g.game_variables[2] == 0) else False
            Sound.play_escape()
            if _ruby_truthy(success):
                self.process_abort()
            else:
                self._escape_ratio += 0.1
                g.game_message.add(RubyString('\\.') + Vocab.EscapeFailure)
                g.game_party.clear_actions()
            self.wait_for_message()
            return success
    BattleManager = _reopen_class(BattleManager, _base_BattleManager)