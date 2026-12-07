"""Mock engine classes: Win32API, Sound, Audio, RPG.

These are crash-free stubs. ``Win32API`` never performs real ctypes calls.
``Sound``/``Audio``/``RPG`` are no-op shims so scripts that reference them
don't crash."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from engine.debug_stub import stub_log
from engine.ruby.macros import attr_accessor
from engine.ruby.metaprogramming import RubyClassMeta, RubyObject, _classmethod

if TYPE_CHECKING:
    from engine.ruby.rb_time import Time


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


class Audio:
    """RGSS Audio module — BGM/BGS/ME/SE playback.

    Delegates to :mod:`engine.core.audio` (SDL_mixer) for real playback.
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


def _is_save_relative_path(norm_rel: str) -> bool:
    """Return True for relative save-data paths (e.g. ``Save01.rvdata2``) that
    live exclusively inside ``<game_dir>/.snakeoil/saves/`` so SnakeOil never
    clobbers or misreads incompatible Windows Ruby Marshal saves in ``<game_dir>``.
    """
    low = norm_rel.lstrip("./").lower()
    if low.startswith(("data/", "graphics/", "audio/", "movies/", "fonts/")):
        return False
    base = low.rsplit("/", 1)[-1]
    return base.startswith("save") or base.endswith((".rvdata2", ".rvdata", ".rxdata"))


def _get_saves_dir() -> str:
    """Return ``<game_dir>/.snakeoil/saves`` when a game dir is active, else ``""``."""
    import os

    from . import archive

    game_dir = archive.get_game_dir()
    if not game_dir:
        return ""
    return os.path.join(game_dir, ".snakeoil", "saves")


def _resolve_game_path(path: Any, *, for_write: bool = False) -> str:
    """Resolve a Ruby ``File``/``FileTest``/``Dir`` path against the active game.

    - Absolute paths (and runs with no active game dir) pass through as-is.
    - Writes (and deletes/mkdir) always go to ``<game_dir>/.snakeoil/saves/``
      so SnakeOil never mutates the original game folder or its own repo cwd.
    - Reads check ``<game_dir>/.snakeoil/saves/`` first, then fall back to
      ``<game_dir>/`` (with case-insensitive lookup) for non-save game assets.
    """
    import os

    from . import archive

    p = str(path).replace("\\", "/")
    if os.path.isabs(p):
        return p
    game_dir = archive.get_game_dir()
    if not game_dir:
        return p
    saves_dir = os.path.join(game_dir, ".snakeoil", "saves")
    in_saves = os.path.join(saves_dir, p)
    if for_write or _is_save_relative_path(p) or os.path.exists(in_saves):
        return in_saves
    in_game = os.path.join(game_dir, p)
    if os.path.exists(in_game):
        return in_game
    loose = archive.resolve_loose(p)
    return loose if loose else in_game


class FileTest(metaclass=RubyClassMeta):
    """Ruby ``FileTest`` module — file test functions."""

    @staticmethod
    def exist(filename: str) -> bool:
        """Ruby ``FileTest.exist?``."""
        import os

        return os.path.exists(_resolve_game_path(filename))

    @staticmethod
    def directory(filename: str) -> bool:
        """Ruby ``FileTest.directory?``."""
        import os

        return os.path.isdir(_resolve_game_path(filename))

    @staticmethod
    def file(filename: str) -> bool:
        """Ruby ``FileTest.file?``."""
        import os

        return os.path.isfile(_resolve_game_path(filename))

    @staticmethod
    def size(filename: str) -> int:
        """Ruby ``FileTest.size``."""
        import os

        try:
            return os.path.getsize(_resolve_game_path(filename))
        except OSError:
            return 0


class File(metaclass=RubyClassMeta):
    """Ruby ``File`` class — file I/O and path operations.

    Implements path utilities (``basename``, ``dirname``, ``extname``,
    ``expand_path``, ``join``) per the Ruby 1.9 manual, plus ``exist?``,
    ``directory?``, ``file?``, ``mtime``, ``delete``, and ``open``.
    """

    @staticmethod
    def exist(filename: str) -> bool:
        """Ruby ``File.exist?`` — delegate to FileTest."""
        return FileTest.exist(filename)

    @staticmethod
    def directory(filename: str) -> bool:
        """Ruby ``File.directory?`` — delegate to FileTest."""
        return FileTest.directory(filename)

    @staticmethod
    def file(filename: str) -> bool:
        """Ruby ``File.file?`` — delegate to FileTest."""
        return FileTest.file(filename)

    @staticmethod
    def basename(filename: str, suffix: str | None = None) -> str:
        """Ruby ``File.basename(path[, suffix])`` — last component of a path.

        If *suffix* is given and matches the end of the name, it is stripped.
        ``".*"`` strips any extension.
        """
        import os

        name = os.path.basename(str(filename).replace("\\", "/"))
        if suffix is not None:
            sfx = str(suffix)
            if sfx == ".*":
                root, _ = os.path.splitext(name)
                name = root if root else name
            elif name.endswith(sfx) and len(sfx) <= len(name):
                name = name[: -len(sfx)]
        return name

    @staticmethod
    def dirname(filename: str) -> str:
        """Ruby ``File.dirname(path)`` — directory part of a path."""
        import os

        d = os.path.dirname(str(filename).replace("\\", "/"))
        return d if d else "."

    @staticmethod
    def extname(filename: str) -> str:
        """Ruby ``File.extname(path)`` — the extension including dot, or ""."""
        import os

        name = os.path.basename(str(filename).replace("\\", "/"))
        # Ruby: dotfiles like ".bar" return ""; only the last extension
        if name.startswith("."):
            return ""
        root, ext = os.path.splitext(name)
        return ext

    @staticmethod
    def join(*args: str) -> str:
        """Ruby ``File.join(parts...)`` — join path components with "/"."""
        parts = [str(a) for a in args if a is not None and str(a) != ""]
        return "/".join(p.strip("/") for p in parts)

    @staticmethod
    def expand_path(path: str, default_dir: str | None = None) -> str:
        """Ruby ``File.expand_path(path[, dir])`` — absolute path."""
        import os

        from . import archive

        p = str(path).replace("\\", "/")
        if not os.path.isabs(p):
            base = str(default_dir) if default_dir else (archive.get_game_dir() or os.getcwd())
            p = os.path.join(base, p)
        return os.path.normpath(p)

    @staticmethod
    def mtime(filename: str) -> Time:
        """Ruby ``File.mtime(path)`` — modification time as a ``Time``.

        Raises ``OSError`` for missing files (Ruby raises ``Errno::ENOENT``)
        so the caller's ``rescue Time.at(0)`` fallback actually triggers.
        """
        import os

        from engine.ruby import Time

        return Time.at(os.path.getmtime(_resolve_game_path(filename)))

    @staticmethod
    def delete(*filenames: str) -> int:
        """Ruby ``File.delete(paths...)`` — delete files, return count deleted."""
        import os

        count = 0
        for f in filenames:
            try:
                os.remove(_resolve_game_path(f, for_write=True))
                count += 1
            except OSError:
                pass
        return count

    @staticmethod
    def open(filename: str, mode: Any = "r", *args: Any) -> Any:
        """Ruby ``File.open(path[, mode][, &block])`` — open a file.

        If a block is given (passed as the last callable argument), it is
        called with the ``File`` object, the file is closed in ``finally``,
        and the block's return value is returned. Otherwise, the ``File``
        object is returned.
        """
        import builtins
        import os

        from engine.ruby.metaprogramming import _is_block

        block = None
        if _is_block(mode):
            block = mode
            mode_str = "r"
        else:
            mode_str = str(mode) if mode is not None else "r"
            if args and _is_block(args[-1]):
                block = args[-1]

        # Always open an underlying binary handle so both Marshal.dump/load
        # (pickle) and RubyString read/write work seamlessly.
        base_mode = mode_str.replace("b", "").replace("t", "") or "r"
        if base_mode not in ("r", "w", "a", "r+", "w+", "a+"):
            base_mode = "r"
        py_mode = base_mode + "b"

        is_write = any(c in base_mode for c in ("w", "a", "+"))
        path_str = _resolve_game_path(filename, for_write=is_write)
        if is_write:
            parent = os.path.dirname(path_str)
            if parent:
                os.makedirs(parent, exist_ok=True)

        f = File()
        f._filename = path_str
        f._mode = mode_str
        f._fp = builtins.open(path_str, py_mode)
        if block is not None:
            try:
                return block(f)
            finally:
                f.close()
        return f

    def read(self: Any, *args: Any) -> Any:
        """Ruby ``file.read([length])`` (instance method)."""
        from engine.ruby.string import RubyString

        fp = getattr(self, "_fp", None)
        if fp is None or fp.closed:
            return RubyString("")
        raw = fp.read(int(args[0])) if args and args[0] is not None else fp.read()
        try:
            return RubyString(raw.decode("utf-8"))
        except UnicodeDecodeError:
            return RubyString(raw.decode("latin-1"))

    @_classmethod(prior=read)
    def read(cls: Any, *args: Any) -> Any:  # noqa: F811
        """Ruby ``File.read(path)`` (class method)."""
        from engine.ruby.string import RubyString

        if not args:
            return RubyString("")
        with File.open(args[0], "rb") as fp_obj:
            raw = fp_obj._fp.read()
        try:
            return RubyString(raw.decode("utf-8"))
        except UnicodeDecodeError:
            return RubyString(raw.decode("latin-1"))

    def write(self: Any, *args: Any) -> int:
        """Ruby ``file.write(data)`` (instance method)."""
        fp = getattr(self, "_fp", None)
        if fp is None or fp.closed or not args:
            return 0
        data = args[0]
        raw = data if isinstance(data, (bytes, bytearray)) else str(data).encode("utf-8")
        return fp.write(raw)

    @_classmethod(prior=write)
    def write(cls: Any, *args: Any) -> int:  # noqa: F811
        """Ruby ``File.write(path, data)`` (class method)."""
        if len(args) < 2:
            return 0
        path, data = args[0], args[1]
        with File.open(path, "wb") as fp_obj:
            return fp_obj.write(data)

    def close(self) -> None:
        """Close the underlying file handle."""
        fp = getattr(self, "_fp", None)
        if fp is not None and not fp.closed:
            fp.close()

    def closed_is(self) -> bool:
        fp = getattr(self, "_fp", None)
        return fp is None or fp.closed

    closed = closed_is

    def flush(self) -> File:
        fp = getattr(self, "_fp", None)
        if fp is not None and not fp.closed:
            fp.flush()
        return self

    def binmode(self) -> File:
        """Binmode — return self."""
        return self

    def __enter__(self) -> File:
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()


class Dir(metaclass=RubyClassMeta):
    """Ruby ``Dir`` class — directory operations.

    ``Dir.entries(path)`` returns an Array of filenames in *path* (including
    ``.`` and ``..``). ``Dir.glob(pattern)`` / ``Dir[pattern]`` returns matching files.
    """

    @staticmethod
    def entries(path: str) -> Any:
        """Ruby ``Dir.entries`` — list directory contents."""
        import os

        from engine.ruby.array import Array
        from engine.ruby.string import RubyString

        try:
            return Array([".", ".."] + [RubyString(x) for x in os.listdir(_resolve_game_path(path))])
        except OSError:
            return Array()

    @staticmethod
    def glob(pattern: str) -> Any:
        """Ruby ``Dir.glob`` — expand a glob pattern and return matches."""
        import glob as _glob
        import os

        from engine.ruby.array import Array
        from engine.ruby.string import RubyString

        from . import archive

        pat = str(pattern).replace("\\", "/")
        game_dir = archive.get_game_dir()
        if not os.path.isabs(pat) and game_dir:
            saves_dir = _get_saves_dir()
            results: list[str] = []
            seen: set[str] = set()
            roots = [saves_dir] if _is_save_relative_path(pat) else [saves_dir, game_dir]
            for root in roots:
                if not root or not os.path.isdir(root):
                    continue
                for m in sorted(_glob.glob(os.path.join(root, pat))):
                    rel = os.path.relpath(m, root).replace("\\", "/")
                    if rel not in seen:
                        seen.add(rel)
                        results.append(rel)
            return Array(RubyString(p) for p in sorted(results))

        return Array(RubyString(p) for p in sorted(_glob.glob(pat)))

    @classmethod
    def __class_getitem__(cls, pattern: str) -> Any:
        return cls.glob(pattern)

    @staticmethod
    def mkdir(path: str, *args: Any) -> int:
        """Ruby ``Dir.mkdir(path[, mode])`` — create directory."""
        import os

        os.makedirs(_resolve_game_path(path, for_write=True), exist_ok=True)
        return 0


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
                Audio.bgm_play("Audio/BGM/" + str(self._name), int(self._volume), int(self._pitch), int(pos))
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
                Audio.bgs_play("Audio/BGS/" + str(self._name), int(self._volume), int(self._pitch), int(pos))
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
                Audio.me_play("Audio/ME/" + str(self._name), int(self._volume), int(self._pitch))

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
                Audio.se_play("Audio/SE/" + str(self._name), int(self._volume), int(self._pitch))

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
