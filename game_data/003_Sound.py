# Transpiled by SnakeOil
_base_Sound = globals().get('Sound', RubyObject)

class Sound(_base_Sound):

    @_classmethod
    def play_system_sound(self, n):
        return g.data_system.sounds()[n].play()

    @_classmethod
    def play_cursor(self):
        return self.play_system_sound(0)

    @_classmethod
    def play_ok(self):
        return self.play_system_sound(1)

    @_classmethod
    def play_cancel(self):
        return self.play_system_sound(2)

    @_classmethod
    def play_buzzer(self):
        return self.play_system_sound(3)

    @_classmethod
    def play_equip(self):
        return self.play_system_sound(4)

    @_classmethod
    def play_save(self):
        return self.play_system_sound(5)

    @_classmethod
    def play_load(self):
        return self.play_system_sound(6)

    @_classmethod
    def play_battle_start(self):
        return self.play_system_sound(7)

    @_classmethod
    def play_escape(self):
        return self.play_system_sound(8)

    @_classmethod
    def play_enemy_attack(self):
        return self.play_system_sound(9)

    @_classmethod
    def play_enemy_damage(self):
        return self.play_system_sound(10)

    @_classmethod
    def play_enemy_collapse(self):
        return self.play_system_sound(11)

    @_classmethod
    def play_boss_collapse1(self):
        return self.play_system_sound(12)

    @_classmethod
    def play_boss_collapse2(self):
        return self.play_system_sound(13)

    @_classmethod
    def play_actor_damage(self):
        return self.play_system_sound(14)

    @_classmethod
    def play_actor_collapse(self):
        return self.play_system_sound(15)

    @_classmethod
    def play_recovery(self):
        return self.play_system_sound(16)

    @_classmethod
    def play_miss(self):
        return self.play_system_sound(17)

    @_classmethod
    def play_evasion(self):
        return self.play_system_sound(18)

    @_classmethod
    def play_magic_evasion(self):
        return self.play_system_sound(19)

    @_classmethod
    def play_reflection(self):
        return self.play_system_sound(20)

    @_classmethod
    def play_shop(self):
        return self.play_system_sound(21)

    @_classmethod
    def play_use_item(self):
        return self.play_system_sound(22)

    @_classmethod
    def play_use_skill(self):
        return self.play_system_sound(23)
Sound = _reopen_class(Sound, _base_Sound)