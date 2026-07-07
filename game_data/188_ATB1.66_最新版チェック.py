# Transpiled by SnakeOil
_base_ATB = globals().get('ATB', RubyObject)

class ATB(_base_ATB):
    NEW_CHECK = True
ATB = _reopen_class(ATB, _base_ATB)
_base_ATB_NEW_CHECK = globals().get('ATB_NEW_CHECK', RubyObject)

class ATB_NEW_CHECK(_base_ATB_NEW_CHECK):

    @_classmethod
    def ver_check_symbol(self, symbol, version):
        return g.cwinter_script_atb_version[symbol] == version

    @_classmethod
    def ver_check_result_show_true(self, version, name):
        return print(sprintf(RubyString('最新版です：\u3000%.2f\u3000%s'), version, name))

    @_classmethod
    def ver_check_result_show_false(self, version, name):
        text = RubyString('☆最新版ではありません：\u3000') + name + RubyString('')
        text += sprintf(RubyString('\u3000最新verは%.2fです\u3000更新してください'), version)
        print(text)
        return msgbox(RubyString('ＡＴＢ最新版チェック') + text)

    @_classmethod
    def ver_check_result_show_error(self, version, name):
        text = RubyString('★最新版チェックスクリプトが最新版ではありません') + RubyString('')
        text += sprintf(RubyString('\u3000最新verは%.2f以上です\u3000更新してください'), version)
        print(text)
        return msgbox(RubyString('ＡＴＢ最新版チェック') + text)

    @_classmethod
    def ver_check_symbol_show(self, symbol, version, name):
        if _ruby_truthy(g.cwinter_script_atb_version[symbol] == version):
            return self.ver_check_result_show_true(version, name)
        elif _ruby_truthy(g.cwinter_script_atb_version[symbol] < version):
            return self.ver_check_result_show_false(version, name)
        elif _ruby_truthy(g.cwinter_script_atb_version[symbol] > version):
            return self.ver_check_result_show_error(g.cwinter_script_atb_version[symbol], name)
        elif True:
            pass

    @_classmethod
    def ver_check_start(self):
        print(RubyString('ＡＴＢ最新版チェックを開始します'))
        print(RubyString(''))
        print(RubyString('ＡＴＢ本体スクリプト'))
        self.ver_check_atb_default()
        print(RubyString(''))
        print(RubyString('ＡＴＢ戦闘システム'))
        self.ver_check_atb_xp()
        self.ver_check_atb_sv()
        return print(RubyString(''))

    @_classmethod
    def ver_check_atb_default(self):
        print(RubyString('確認省略： ATB1.61\u3000※ＡＴＢ\u3000メイン設定'))
        self.ver_check_symbol_show('Scene_Battle', 1.65, RubyString('Scene_Battle'))
        self.ver_check_symbol_show('state_turn_frame', 1.62, RubyString('ステート\u3000ターンフレーム'))
        self.ver_check_symbol_show('Game_Battler1', 1.62, RubyString('Game_Battler'))
        self.ver_check_symbol_show('Game_Battler2_frame_update', 1.6, RubyString('Game_Battler フレーム更新'))
        self.ver_check_symbol_show('Game_Battler3_chant', 1.6, RubyString('Game_Battler 詠唱'))
        self.ver_check_symbol_show('ap_control_state', 1.6, RubyString('※ＡＰ増減ステート\u3000設定'))
        self.ver_check_symbol_show('atb_window_setting', 1.64, RubyString('※ＡＴＢ\u3000ウインドウ設定'))
        print(RubyString('確認省略： ATB1.50\u3000※ゲージ色設定\u3000新'))
        print(RubyString('確認省略： ver1.05\u3000戦闘コマンドカスタム1.05'))
        self.ver_check_symbol_show('status_window', 1.64, RubyString('ステータスウインドウ'))
        return self.ver_check_symbol_show('enemy_gauge', 1.61, RubyString('敵ＡＰゲージ描画'))

    @_classmethod
    def ver_check_atb_xp(self):
        if _ruby_truthy(ATB.xp_style_is()):
            print(RubyString('・外部スクリプト「XPスタイルバトル」が導入されています'))
            if _ruby_truthy(ATB.xp_style_default_is()):
                return self.ver_check_symbol_show('ATB_XP_DE', 1.6, RubyString('ATB_XP_DE デフォルト対応'))
            else:
                print(RubyString('・外部スクリプト「リフォーム\u3000バトルステータス」が導入されています'))
                return self.ver_check_symbol_show('ATB_XP_RE', 1.6, RubyString('ATB_XP_RE リフォーム対応'))

    @_classmethod
    def ver_check_atb_sv(self):
        if _ruby_truthy(ATB.sideview_is()):
            print(RubyString('・外部スクリプト「サイドビューAce」が導入されています'))
            return self.ver_check_symbol_show('ATB_SV', 1.61, RubyString('ATB SideView対応'))

    @_classmethod
    def ver_check_atb_ex(self):
        pass
    if _ruby_truthy(g.TEST and ATB.NEW_CHECK):
        ver_check_start()
ATB_NEW_CHECK = _reopen_class(ATB_NEW_CHECK, _base_ATB_NEW_CHECK)