"""Ruby exception classes.

Ruby's exception hierarchy (per ``.tmp/rgss/s_exceptions.html``):

    Exception
      NoMemoryError
      ScriptError
        NotImplementedError
        SyntaxError
      StandardError
        ArgumentError
        IndexError
        IOError
          EOFError
        LocalJumpError
        NameError
          NoMethodError
        RangeError
          FloatDomainError
        RegexpError
        RuntimeError
        SystemCallError
        SystemStackError
        TypeError
        ZeroDivisionError
        RGSSError          (RGSS internal — disposed Bitmap/Sprite access)
      SystemExit
      fatal                (not visible — omitted)

Design: Ruby exceptions that share a name AND semantics with a Python builtin
are aliased to the Python builtin so ``rescue X`` (→ ``except X``) catches
Python-internal instances of that exception too (e.g. a Python ``TypeError``
from a bad operation is caught by ``rescue TypeError``). Ruby-specific
exceptions with no Python equivalent are new classes under ``StandardError``.

The hierarchy is not perfectly Ruby-faithful (e.g. Python's ``NotImplementedError``
is not under our ``ScriptError``), but no script does ``rescue ScriptError``;
the names exist so ``raise``/``rescue`` resolve.
"""

import builtins as _builtins
from typing import Any

from .metaprogramming import RubyClassMeta


class StandardError(Exception, metaclass=RubyClassMeta):
    """Ruby ``StandardError`` — common base for most runtime errors.

    ``rescue`` with no class catches ``StandardError`` and subclasses in Ruby.
    (The transpiler maps bare ``rescue`` to ``except Exception``, which is a
    superset — close enough.)
    """

    def message(self) -> Any:
        from .string import RubyString

        return RubyString(str(self))

    def backtrace(self) -> Any:
        import traceback

        from .array import Array
        from .string import RubyString

        if self.__traceback__ is None:
            return Array()
        return Array(RubyString(line.rstrip("\n")) for line in traceback.format_tb(self.__traceback__))


class RGSSError(StandardError):
    """RGSS internal error (e.g. accessing a disposed Bitmap/Sprite).

    Per ``.tmp/rgss/gc_rgsserror.html``: superclass is ``StandardError``.
    """


class RGSSReset(Exception, metaclass=RubyClassMeta):
    """RGSS F12 reset signal.

    Per ``.tmp/rgss/gc_rgssreset.html``: superclass is ``Exception`` (NOT
    ``StandardError``) so bare ``rescue`` does not swallow game resets.
    """

    message = StandardError.message
    backtrace = StandardError.backtrace


# --- Ruby-specific exceptions (no Python equivalent) ---

class ArgumentError(StandardError):
    """Wrong number of arguments or invalid argument values."""


class RangeError(StandardError):
    """Value out of range (e.g. integer conversion overflow)."""


class FloatDomainError(RangeError):
    """Converting Infinity/NaN to Integer, or comparing to NaN."""


class NoMethodError(_builtins.NameError):
    """Calling an undefined method. Ruby: ``NoMethodError < NameError``.

    Subclasses Python's ``NameError`` so ``rescue NameError`` catches both
    Python-internal ``NameError`` (undefined constant) and ``NoMethodError``.
    """


class RegexpError(StandardError):
    """Regular expression compilation failure."""


class SystemCallError(StandardError):
    """System call failure (Ruby ``Errno::EXXX`` base)."""


class SystemStackError(StandardError):
    """Stack overflow."""


class LocalJumpError(StandardError):
    """No jump destination for ``next``/``break``/``return``."""


class NoMemoryError(Exception):
    """Memory allocation failure."""


class ScriptError(Exception):
    """Script error (base for ``NotImplementedError``/``SyntaxError``)."""


# --- Aliases for Python builtins with the same name + semantics ---
# These catch Python-internal instances too (e.g. ``1 + "a"`` → Python
# ``TypeError`` is caught by ``rescue TypeError``).

TypeError = _builtins.TypeError
RuntimeError = _builtins.RuntimeError
ZeroDivisionError = _builtins.ZeroDivisionError
NotImplementedError = _builtins.NotImplementedError
IndexError = _builtins.IndexError
IOError = _builtins.OSError  # Py3: IOError is an alias of OSError
EOFError = _builtins.EOFError
NameError = _builtins.NameError
SyntaxError = _builtins.SyntaxError
SystemExit = _builtins.SystemExit


class RubySystemExit(_builtins.SystemExit):
    """Python ``SystemExit`` subclass with Ruby ``#status`` and ``#success?`` methods."""

    def status(self) -> int:
        return self.code if isinstance(self.code, int) else 0

    def success_is(self) -> bool:
        return self.status() == 0

    success = success_is


class _ErrnoMeta(type):
    def __getattr__(cls, name: str) -> type:
        if name.startswith("E"):
            return _builtins.OSError
        raise AttributeError(name)


class Errno(metaclass=_ErrnoMeta):
    """Ruby ``Errno`` module mapping POSIX ``E*`` constants to Python ``OSError`` subclasses."""

    ENOENT = _builtins.FileNotFoundError
    EEXIST = _builtins.FileExistsError
    EACCES = _builtins.PermissionError
    EPERM = _builtins.PermissionError
    EISDIR = _builtins.IsADirectoryError
    ENOTDIR = _builtins.NotADirectoryError
