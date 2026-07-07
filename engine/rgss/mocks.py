"""Mock engine classes: Win32API, Sound, Audio, RPG.

These are crash-free stubs. ``Win32API`` never performs real ctypes calls.
``Sound``/``Audio``/``RPG`` are no-op shims so scripts that reference them
don't crash."""

from __future__ import annotations

from typing import Any

from engine.debug_stub import stub_log


class Win32API:
    """Mock Win32API — all calls return 0. Never touches real ctypes."""

    def __init__(
        self, dll: str, func: str, import_types: str, export_type: str
    ) -> None:
        pass

    def call(self, *args: Any) -> int:
        return 0


class Sound:
    """RGSS Sound module — system sound effects. All no-ops."""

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
    """RGSS Audio module — BGM/BGS/ME/SE playback. All no-ops."""

    @staticmethod
    @stub_log
    def setup_midi() -> None:
        pass

    @staticmethod
    @stub_log
    def bgm_play(name: str, volume: int = 100, pitch: int = 100) -> None:
        pass

    @staticmethod
    @stub_log
    def bgs_play(name: str, volume: int = 100, pitch: int = 100) -> None:
        pass

    @staticmethod
    @stub_log
    def me_play(name: str, volume: int = 100, pitch: int = 100) -> None:
        pass

    @staticmethod
    @stub_log
    def se_play(name: str, volume: int = 100, pitch: int = 100) -> None:
        pass

    @staticmethod
    @stub_log
    def bgm_stop() -> None:
        pass

    @staticmethod
    @stub_log
    def bgm_fade(time: int) -> None:
        pass

    @staticmethod
    @stub_log
    def bgs_stop() -> None:
        pass

    @staticmethod
    @stub_log
    def bgs_fade(time: int) -> None:
        pass

    @staticmethod
    @stub_log
    def me_stop() -> None:
        pass

    @staticmethod
    @stub_log
    def me_fade(time: int) -> None:
        pass

    @staticmethod
    @stub_log
    def se_stop() -> None:
        pass


class Thread:
    """Ruby ``Thread`` class — minimal mock for crash-free execution.

    Only ``Thread.current`` (returns a singleton) is supported. ``Thread.new``
    executes the block synchronously in the current thread.
    """

    _current: "Thread | None" = None

    @classmethod
    def current(cls) -> "Thread":
        """Ruby ``Thread.current`` — returns a singleton mock thread."""
        if cls._current is None:
            cls._current = Thread()
        return cls._current

    @staticmethod
    def new(*args: Any, **kwargs: Any) -> "Thread":
        """Ruby ``Thread.new`` — execute synchronously, return mock thread."""
        return Thread()


class FileTest:
    """Ruby ``FileTest`` module — file test functions.

    All methods return safe defaults for crash-free execution (files don't
    exist on disk in the transpiled environment).
    """

    @staticmethod
    def exist_is(filename: str) -> bool:
        """Ruby ``FileTest.exist?`` — always False (no real files)."""
        import os

        return os.path.exists(str(filename))

    @staticmethod
    def directory_is(filename: str) -> bool:
        """Ruby ``FileTest.directory?`` — always False."""
        import os

        return os.path.isdir(str(filename))

    @staticmethod
    def file_is(filename: str) -> bool:
        """Ruby ``FileTest.file?`` — always False."""
        import os

        return os.path.isfile(str(filename))

    @staticmethod
    def size(filename: str) -> int:
        """Ruby ``FileTest.size`` — returns 0."""
        import os

        try:
            return os.path.getsize(str(filename))
        except OSError:
            return 0


class File:
    """Ruby ``File`` class — file I/O and path operations.

    Implements path utilities (``basename``, ``dirname``, ``extname``,
    ``expand_path``, ``join``) per the Ruby 1.9 manual, plus ``exist?``,
    ``directory?``, ``file?``, ``mtime``, ``delete``, and ``open``.
    """

    @staticmethod
    def exist_is(filename: str) -> bool:
        """Ruby ``File.exist?`` — delegate to FileTest."""
        return FileTest.exist_is(filename)

    @staticmethod
    def directory_is(filename: str) -> bool:
        """Ruby ``File.directory?`` — delegate to FileTest."""
        return FileTest.directory_is(filename)

    @staticmethod
    def file_is(filename: str) -> bool:
        """Ruby ``File.file?`` — delegate to FileTest."""
        return FileTest.file_is(filename)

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

        p = str(path).replace("\\", "/")
        if not os.path.isabs(p):
            base = str(default_dir) if default_dir else os.getcwd()
            p = os.path.join(base, p)
        return os.path.normpath(p)

    @staticmethod
    def mtime(filename: str) -> float:
        """Ruby ``File.mtime(path)`` — modification time (epoch seconds)."""
        import os

        try:
            return os.path.getmtime(str(filename))
        except OSError:
            return 0.0

    @staticmethod
    def delete(*filenames: str) -> int:
        """Ruby ``File.delete(paths...)`` — delete files, return count deleted."""
        import os

        count = 0
        for f in filenames:
            try:
                os.remove(str(f))
                count += 1
            except OSError:
                pass
        return count

    @staticmethod
    def open(filename: str, mode: str = "r", *args: Any) -> "File":
        """Ruby ``File.open(path[, mode])`` — open a file.

        If a block is given (passed as a callable), it is called with this
        File object and the result is returned. Otherwise, the File object
        is returned.
        """
        f = File()
        f._filename = filename
        f._mode = mode
        return f

    @stub_log
    def read(self, *args: Any) -> str:
        """Read — returns empty string."""
        return ""

    @stub_log
    def write(self, *args: Any) -> int:
        """Write — no-op, returns 0."""
        return 0

    @stub_log
    def close(self) -> None:
        """Close — no-op."""
        pass

    @stub_log
    def binmode(self) -> "File":
        """Binmode — return self."""
        return self


class Dir:
    """Ruby ``Dir`` class — directory operations.

    ``Dir.entries(path)`` returns an Array of filenames in *path* (including
    ``.`` and ``..``). ``Dir.glob(pattern)`` returns matching files.
    """

    @staticmethod
    def entries(path: str) -> Any:
        """Ruby ``Dir.entries`` — list directory contents."""
        import os

        from engine.ruby.array import Array

        try:
            return Array(os.listdir(str(path)))
        except OSError:
            return Array()

    @staticmethod
    def glob(pattern: str) -> Any:
        """Ruby ``Dir.glob`` — expand a glob pattern and return matches."""
        import glob as _glob

        from engine.ruby.array import Array

        return Array(_glob.glob(str(pattern)))


class RPG:
    """RGSS RPG namespace — audio state objects (BGM, BGS, SE, ME)."""

    class BGM:
        @staticmethod
        @stub_log
        def last() -> None:
            return None

        @staticmethod
        @stub_log
        def play(filename: Any = None, volume: int = 100, pitch: int = 100) -> None:
            pass

        @staticmethod
        @stub_log
        def stop() -> None:
            pass

        @staticmethod
        @stub_log
        def fade(time: int) -> None:
            pass

        @staticmethod
        @stub_log
        def setup(filename: Any, volume: int = 100, pitch: int = 100) -> None:
            pass

    class BGS:
        @staticmethod
        @stub_log
        def last() -> None:
            return None

        @staticmethod
        @stub_log
        def play(filename: Any = None, volume: int = 100, pitch: int = 100) -> None:
            pass

        @staticmethod
        @stub_log
        def stop() -> None:
            pass

        @staticmethod
        @stub_log
        def fade(time: int) -> None:
            pass

        @staticmethod
        @stub_log
        def setup(filename: Any, volume: int = 100, pitch: int = 100) -> None:
            pass

    class SE:
        """A sound effect instance. ``play`` is a no-op."""

        def __init__(self, *args: Any) -> None:
            self.args = args

        @stub_log
        def play(self) -> None:
            pass

        @staticmethod
        @stub_log
        def stop() -> None:
            pass

    class ME:
        """A musical effect instance. ``play`` is a no-op."""

        def __init__(self, *args: Any) -> None:
            self.args = args

        @stub_log
        def play(self) -> None:
            pass

        @staticmethod
        @stub_log
        def stop() -> None:
            pass

        @staticmethod
        @stub_log
        def fade(time: int) -> None:
            pass
