# Transpiled by SnakeOil
_base_MR_FOOT_STEP_SE = globals().get('MR_FOOT_STEP_SE', RubyObject)

class MR_FOOT_STEP_SE(_base_MR_FOOT_STEP_SE):
    ENABLE_SW = 67
    DASH_KEY = 'Z'
    STEP_SE = Hash({1: Array([Array([RubyString('Blow1'), 40, 80]), Array([RubyString('Blow1'), 40, 60]), Array([RubyString('Blow1'), 50, 70]), Array([RubyString('Blow1'), 50, 50])]), 2: Array([Array([RubyString('Blow1'), 40, 80]), Array([RubyString('Blow1'), 40, 60]), Array([RubyString('Blow1'), 50, 70]), Array([RubyString('Blow1'), 50, 50])]), 3: Array([Array([RubyString('Bow2'), 40, 100]), Array([RubyString('Bow2'), 40, 80]), Array([RubyString('Bow2'), 50, 90]), Array([RubyString('Bow2'), 50, 70])]), 4: Array([Array([RubyString('Switch1'), 40, 85]), Array([RubyString('Switch1'), 40, 65]), Array([RubyString('Switch1'), 50, 75]), Array([RubyString('Switch1'), 50, 55])]), 5: Array([Array([RubyString('Knock'), 60, 50]), Array([RubyString('Knock'), 60, 70]), Array([RubyString('Knock'), 70, 60]), Array([RubyString('Knock'), 70, 80])]), 6: Array([Array([RubyString('Blow6'), 40, 50]), Array([RubyString('Blow6'), 40, 70]), Array([RubyString('Blow6'), 50, 60]), Array([RubyString('Blow6'), 50, 80])]), 7: Array([Array([RubyString('Earth6'), 40, 50]), Array([RubyString('Earth6'), 40, 70]), Array([RubyString('Earth6'), 50, 60]), Array([RubyString('Earth6'), 50, 80])])})
MR_FOOT_STEP_SE = _reopen_class(MR_FOOT_STEP_SE, _base_MR_FOOT_STEP_SE)
_base_Game_Player = globals().get('Game_Player', RubyObject)

class Game_Player(_base_Game_Player):

    def update_animation(self):
        self.update_anime_count()
        if _ruby_truthy(self._anime_count > 18 - self.real_move_speed() * 2):
            self.update_anime_pattern()
            self._anime_count = 0
            return self.walking_se()

    def walking_se(self):
        if _ruby_truthy(g.game_switches[MR_FOOT_STEP_SE.ENABLE_SW]):
            pass
        elif _ruby_truthy(self.moving_is() and (self._pattern == 1 or self._pattern == 3)):
            t_tag = self.terrain_tag()
            step_se_info = MR_FOOT_STEP_SE.STEP_SE[t_tag]
            step_se_id = 0
            if _ruby_truthy(step_se_info != None):
                if _ruby_truthy(self._pattern == 1):
                    step_se_id = 0
                else:
                    step_se_id = 1
                if _ruby_truthy(Input.press_is(MR_FOOT_STEP_SE.DASH_KEY)):
                    step_se_id = step_se_id + 2
                if _ruby_truthy(len(step_se_info) == 4):
                    if _ruby_truthy(len(step_se_info[step_se_id]) == 3):
                        se = RPG.SE(step_se_info[step_se_id][0], step_se_info[step_se_id][1], step_se_info[step_se_id][2])
                        return se.play()
                    else:
                        return print(RubyString('地形タグ') + str(t_tag) + RubyString(':効果音の設定に誤り？'))
                else:
                    return print(RubyString('地形タグ') + str(t_tag) + RubyString(':足音が４種(歩1,歩2,走1,走2)ではない？'))
            else:
                return print(RubyString('地形タグ') + str(t_tag) + RubyString(':設定されていない地形タグ'))
Game_Player = _reopen_class(Game_Player, _base_Game_Player)