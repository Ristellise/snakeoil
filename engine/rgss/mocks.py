"""Mock engine classes: Win32API, Sound, Audio, RPG.

These are crash-free stubs. ``Win32API`` never performs real ctypes calls.
``Sound``/``Audio``/``RPG`` are no-op shims so scripts that reference them
don't crash."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from engine.debug_stub import stub_log
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyClassMeta, RubyObject
from engine.ruby.rb_io import Dir, File, FileTest, _get_saves_dir, _is_save_relative_path, _resolve_game_path  # noqa: F401
from engine.ruby.string import RubyString

if TYPE_CHECKING:
    pass


class Sound(RubyObject):
    """RGSS Sound module — system sound effects."""

    @staticmethod
    @stub_log
    def play_escape() -> None:
        pass

    @staticmethod
    @stub_log
    def play_ok() -> None:
        pass

    @staticmethod
    @stub_log
    def play_cancel() -> None:
        pass

    @staticmethod
    @stub_log
    def play_cursor() -> None:
        pass

    @staticmethod
    @stub_log
    def play_buzzer() -> None:
        pass

    @staticmethod
    @stub_log
    def play_save() -> None:
        pass

    @staticmethod
    @stub_log
    def play_load() -> None:
        pass

    @staticmethod
    @stub_log
    def play_shop() -> None:
        pass

    @staticmethod
    @stub_log
    def play_equip() -> None:
        pass

    @staticmethod
    @stub_log
    def play_actor_damage() -> None:
        pass

    @staticmethod
    @stub_log
    def play_actor_collapse() -> None:
        pass

    @staticmethod
    @stub_log
    def play_enemy_damage() -> None:
        pass

    @staticmethod
    @stub_log
    def play_enemy_collapse() -> None:
        pass

    @staticmethod
    @stub_log
    def play_boss_collapse1() -> None:
        pass

    @staticmethod
    @stub_log
    def play_boss_collapse2() -> None:
        pass

    @staticmethod
    @stub_log
    def play_battle_start() -> None:
        pass

    @staticmethod
    @stub_log
    def play_enemy_attack() -> None:
        pass

    @staticmethod
    @stub_log
    def play_evasion() -> None:
        pass

    @staticmethod
    @stub_log
    def play_magic_evasion() -> None:
        pass

    @staticmethod
    @stub_log
    def play_miss() -> None:
        pass

    @staticmethod
    @stub_log
    def play_recovery() -> None:
        pass

    @staticmethod
    @stub_log
    def play_reflection() -> None:
        pass

    @staticmethod
    @stub_log
    def play_use_item() -> None:
        pass

    @staticmethod
    @stub_log
    def play_use_skill() -> None:
        pass


class Audio(metaclass=RubyClassMeta):
    """RGSS Audio module — BGM/BGS/ME/SE playback.

    Delegates to :mod:`engine.core.audio` (Urusai / SoLoud) for real playback.
    """

    @staticmethod
    def setup_midi() -> None:
        from engine.core import audio
        audio.setup_midi()

    @staticmethod
    def bgm_play(name: str, volume: int = 100, pitch: int = 100, pos: int = 0) -> None:
        from engine.core import audio
        audio.bgm_play(name, volume, pitch, pos)

    @staticmethod
    def bgs_play(name: str, volume: int = 100, pitch: int = 100, pos: int = 0) -> None:
        from engine.core import audio
        audio.bgs_play(name, volume, pitch, pos)

    @staticmethod
    def me_play(name: str, volume: int = 100, pitch: int = 100) -> None:
        from engine.core import audio
        audio.me_play(name, volume, pitch)

    @staticmethod
    def se_play(name: str, volume: int = 100, pitch: int = 100) -> None:
        from engine.core import audio
        audio.se_play(name, volume, pitch)

    @staticmethod
    def bgm_stop() -> None:
        from engine.core import audio
        audio.bgm_stop()

    @staticmethod
    def bgm_fade(time: int) -> None:
        from engine.core import audio
        audio.bgm_fade(time)

    @staticmethod
    def bgs_stop() -> None:
        from engine.core import audio
        audio.bgs_stop()

    @staticmethod
    def bgs_fade(time: int) -> None:
        from engine.core import audio
        audio.bgs_fade(time)

    @staticmethod
    def me_stop() -> None:
        from engine.core import audio
        audio.me_stop()

    @staticmethod
    def me_fade(time: int) -> None:
        from engine.core import audio
        audio.me_fade(time)

    @staticmethod
    def se_stop() -> None:
        from engine.core import audio
        audio.se_stop()

    @staticmethod
    def bgm_pos() -> int:
        from engine.core import audio
        return audio.bgm_pos()

    @staticmethod
    def bgs_pos() -> int:
        from engine.core import audio
        return audio.bgs_pos()


class Thread:
    """Ruby ``Thread`` class — minimal mock for crash-free execution.

    Only ``Thread.current`` (returns a singleton) is supported. ``Thread.new``
    executes the block synchronously in the current thread.
    """

    _current: Thread | None = None

    @classmethod
    def current(cls) -> Thread:
        """Ruby ``Thread.current`` — returns a singleton mock thread."""
        if cls._current is None:
            cls._current = Thread()
        return cls._current

    @staticmethod
    def new(*args: Any, **kwargs: Any) -> Thread:
        """Ruby ``Thread.new`` — execute synchronously, return mock thread."""
        return Thread()


class RPG:
    """RGSS RPG namespace — audio state objects (BGM, BGS, SE, ME).

    Implements ``RPG::AudioFile`` and its subclasses per the RGSS3 manual.
    Each subclass wraps the corresponding ``Audio`` module method.
    """

    class AudioFile(RubyObject):
        """Superclass of BGM, BGS, ME, SE. Holds name/volume/pitch."""

        _name: str = ""
        _volume: int = 100
        _pitch: int = 100
        attr_accessor("name", "volume", "pitch")

        def __init__(self, name: str = "", volume: int = 100, pitch: int = 100) -> None:
            self._name = str(name) if name else ""
            self._volume = volume
            self._pitch = pitch

    class BGM(AudioFile):
        """Background music. ``play`` calls ``Audio.bgm_play``."""

        _last: RPG.BGM | None = None
        _pos: int = 0
        attr_accessor("pos")

        def __init__(self, name: str = "", volume: int = 100, pitch: int = 100) -> None:
            super().__init__(name, volume, pitch)
            self._pos = 0

        def play(self, pos: int = 0) -> None:
            if not self._name:
                Audio.bgm_stop()
                RPG.BGM._last = RPG.BGM()
            else:
                Audio.bgm_play(
                    RubyString("Audio/BGM/" + str(self._name)),
                    int(self._volume),
                    int(self._pitch),
                    int(pos),
                )
                RPG.BGM._last = self.clone()

        def replay(self) -> None:
            self.play(self._pos)

        @classmethod
        def stop(cls) -> None:
            Audio.bgm_stop()
            cls._last = RPG.BGM()

        @classmethod
        def fade(cls, time: int) -> None:
            Audio.bgm_fade(time)
            cls._last = RPG.BGM()

        @classmethod
        def last(cls) -> RPG.BGM:
            if cls._last is None:
                cls._last = RPG.BGM()
            cls._last._pos = Audio.bgm_pos()
            return cls._last

        def clone(self) -> RPG.BGM:
            c = RPG.BGM(self._name, self._volume, self._pitch)
            c._pos = self._pos
            return c

    class BGS(AudioFile):
        """Background sound. ``play`` calls ``Audio.bgs_play``."""

        _last: RPG.BGS | None = None
        _pos: int = 0
        attr_accessor("pos")

        def __init__(self, name: str = "", volume: int = 80, pitch: int = 100) -> None:
            super().__init__(name, volume, pitch)
            self._pos = 0

        def play(self, pos: int = 0) -> None:
            if not self._name:
                Audio.bgs_stop()
                RPG.BGS._last = RPG.BGS()
            else:
                Audio.bgs_play(
                    RubyString("Audio/BGS/" + str(self._name)),
                    int(self._volume),
                    int(self._pitch),
                    int(pos),
                )
                RPG.BGS._last = self.clone()

        def replay(self) -> None:
            self.play(self._pos)

        @classmethod
        def stop(cls) -> None:
            Audio.bgs_stop()
            cls._last = RPG.BGS()

        @classmethod
        def fade(cls, time: int) -> None:
            Audio.bgs_fade(time)
            cls._last = RPG.BGS()

        @classmethod
        def last(cls) -> RPG.BGS:
            if cls._last is None:
                cls._last = RPG.BGS()
            cls._last._pos = Audio.bgs_pos()
            return cls._last

        def clone(self) -> RPG.BGS:
            c = RPG.BGS(self._name, self._volume, self._pitch)
            c._pos = self._pos
            return c

    class ME(AudioFile):
        """Musical effect. ``play`` calls ``Audio.me_play``."""

        def __init__(self, name: str = "", volume: int = 100, pitch: int = 100) -> None:
            super().__init__(name, volume, pitch)

        def play(self) -> None:
            if not self._name:
                Audio.me_stop()
            else:
                Audio.me_play(
                    RubyString("Audio/ME/" + str(self._name)),
                    int(self._volume),
                    int(self._pitch),
                )

        @classmethod
        def stop(cls) -> None:
            Audio.me_stop()

        @classmethod
        def fade(cls, time: int) -> None:
            Audio.me_fade(time)

    class SE(AudioFile):
        """Sound effect. ``play`` calls ``Audio.se_play``."""

        _volume: int = 80

        def __init__(self, name: str = "", volume: int = 80, pitch: int = 100) -> None:
            super().__init__(name, volume, pitch)

        def play(self) -> None:
            if self._name:
                Audio.se_play(
                    RubyString("Audio/SE/" + str(self._name)),
                    int(self._volume),
                    int(self._pitch),
                )

        @classmethod
        def stop(cls) -> None:
            Audio.se_stop()


# Attach the RPG data classes (BaseItem, UsableItem, EquipItem, Skill, Item,
# Weapon, Armor + inner Feature/Damage/Effect) to the RPG namespace. This runs
# after ``class RPG:`` is fully defined, so ``register`` can setattr on it.
# Importing ``rpg`` here (rather than at module top) avoids a cycle: ``rpg``
# imports only ``engine.ruby.*``, never ``mocks``.
from . import rpg as _rpg_data  # noqa: E402

_rpg_data.register(RPG)
