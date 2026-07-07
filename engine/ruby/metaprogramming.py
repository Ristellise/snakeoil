"""Ruby metaprogramming constructs: ``_classmethod``, module placeholders, ``Struct``.

* ``_classmethod`` — a ``classmethod`` subclass that is also directly callable
  at class body level (Ruby ``def self.m`` can be called bare in the class body).
* ``Enumerable``/``Comparable``/``Kernel``/``Singleton`` — no-op placeholder
  modules (scripts may ``include`` or reference them).
* ``Struct`` — Ruby ``Struct.new(:a, :b)`` returns a class with named accessors."""

from __future__ import annotations

import sys
from typing import Any


def _reopen_class(new_cls: type, base_cls: type) -> type:
    """Reopen a class in-place, matching Ruby semantics.

    When Ruby reopens a class (``class Foo; def bar; end; end``), it modifies
    the existing class — all subclasses automatically see the new methods.
    The transpiler creates a new subclass instead, which breaks this: existing
    subclasses still point to the old class.

    This function detects a reopen (``base_cls.__name__ == new_cls.__name__``
    and they're different objects), copies all new methods from *new_cls* to
    *base_cls*, and returns *base_cls* so the global name points back to the
    original class. If it's not a reopen (new class), returns *new_cls* as-is.

    ``super()`` fix: Python's zero-arg ``super()`` uses a ``__class__`` cell
    variable captured at method definition time. When we copy a method from
    *new_cls* to *base_cls*, the cell still points to *new_cls*, causing
    ``super(new_cls, self)`` to fail because ``self`` is an instance of
    *base_cls*. We patch the cell to point to *base_cls*.
    """
    if (
        getattr(base_cls, "__name__", None) == new_cls.__name__
        and base_cls is not new_cls
    ):
        import ctypes

        _PyCell_Set = ctypes.pythonapi.PyCell_Set
        _PyCell_Set.argtypes = [ctypes.py_object, ctypes.py_object]
        _PyCell_Set.restype = ctypes.c_int

        for k, v in list(vars(new_cls).items()):
            # Skip Python internals and transpiler base vars
            if k in (
                "__dict__", "__weakref__", "__module__", "__qualname__",
                "__doc__", "__bases__", "__mro__", "__subclasshook__",
                "__init_subclass__", "__class__",
            ) or k.startswith("_base_"):
                continue
            # Fix super() __class__ cell to point to base_cls
            if hasattr(v, "__closure__") and v.__closure__:
                for cell in v.__closure__:
                    try:
                        if cell.cell_contents is new_cls:
                            _PyCell_Set(cell, base_cls)
                    except ValueError:
                        # Empty cell
                        pass
            setattr(base_cls, k, v)
        # Propagate included modules: add any new base classes from new_cls
        # to base_cls (e.g. from `include Module` in the reopened class).
        existing_bases = set(base_cls.__bases__)
        new_bases_to_add = [
            b for b in new_cls.__bases__ if b is not base_cls and b not in existing_bases
        ]
        if new_bases_to_add:
            try:
                base_cls.__bases__ = tuple(new_bases_to_add) + base_cls.__bases__
            except TypeError as e:
                # MRO conflict — fall back to copying constants from the
                # included modules directly onto base_cls. This preserves
                # constant access (self.CONST) without MRO issues.
                for nb in new_bases_to_add:
                    for ck, cv in list(vars(nb).items()):
                        if not ck.startswith("__") and not ck.startswith("_base_"):
                            if not hasattr(base_cls, ck):
                                setattr(base_cls, ck, cv)
        return base_cls
    return new_cls


class _classmethod(classmethod):
    """A ``classmethod`` that is also directly callable.

    Ruby ``def self.m`` defines a class method that can be called bare at class
    body level (e.g. ``RESULT = helper(5)``). Python ``classmethod`` objects are
    NOT directly callable, so this adds ``__call__`` that invokes ``__func__``
    with a namespace built from the caller's locals (the class body) as ``cls``.
    Normal calls via ``ClassName.method()`` use the descriptor protocol and are
    unaffected.
    """

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        caller_locals = sys._getframe(1).f_locals
        cls = type("_cls", (object,), dict(caller_locals))
        return self.__func__(cls, *args, **kwargs)


# Ruby core modules that scripts may `include` or reference. These are no-op
# placeholders: `include` is a no-op in this engine, so the module's methods
# aren't actually mixed in. Defining the names just prevents NameError.
class Enumerable:
    """Placeholder for Ruby ``Enumerable`` module (no-op)."""


class Comparable:
    """Placeholder for Ruby ``Comparable`` module (no-op)."""


class Kernel:
    """Placeholder for Ruby ``Kernel`` module (no-op)."""


def instance_eval(*args: Any, **kwargs: Any) -> Any:
    """Ruby ``instance_eval`` — evaluates a block/string in the receiver's context.

    For crash-free execution this is a no-op: the string form is used for
    dynamic method definition (metaprogramming) which we can't safely transpile.
    """
    pass


def class_eval(*args: Any, **kwargs: Any) -> Any:
    """Ruby ``class_eval`` — no-op stub (same rationale as ``instance_eval``)."""
    pass


def module_eval(*args: Any, **kwargs: Any) -> Any:
    """Ruby ``module_eval`` — no-op stub (same rationale as ``instance_eval``)."""
    pass


def define_method(*args: Any, **kwargs: Any) -> Any:
    """Ruby ``define_method`` — no-op stub (dynamic method definition)."""
    pass


class Singleton:
    """Placeholder for Ruby ``Singleton`` module (no-op)."""


class _RubyMethod:
    """Wrapper for Ruby ``Method`` / ``Proc`` objects.

    Supports ``.call``, ``.()`` (``__call__``), ``.to_proc``, and ``===``
    (which calls the wrapped callable).  This lets transpiled code like
    ``@handler[symbol].call`` work when the handler was created via
    ``method(:name)``.
    """

    __slots__ = ("_fn",)

    def __init__(self, fn: Any) -> None:
        self._fn = fn

    def call(self, *args: Any, **kwargs: Any) -> Any:
        return self._fn(*args, **kwargs)

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        return self._fn(*args, **kwargs)

    def to_proc(self) -> "_RubyMethod":
        return self

    def __eq__(self, other: object) -> bool:
        if isinstance(other, _RubyMethod):
            return self._fn == other._fn
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self._fn)


class RubyClassMeta(type):
    """Metaclass for Ruby classes/modules — adds Ruby comparison operators.

    Ruby's ``Module#<=`` (subclass-or-equal), ``#<`` (strict subclass),
    ``#>=``, ``#>`` work on class objects. Python's ``type`` doesn't support
    these, so we add them here.
    """

    def __le__(self, other: type) -> bool:
        return self is other or issubclass(self, other)

    def __lt__(self, other: type) -> bool:
        return self is not other and issubclass(self, other)

    def __ge__(self, other: type) -> bool:
        return self is other or issubclass(other, self)

    def __gt__(self, other: type) -> bool:
        return self is not other and issubclass(other, self)


class RubyObject(metaclass=RubyClassMeta):
    """Base class for all transpiled Ruby classes.

    Ruby instance variables (``@var``) return ``nil`` when unset. The
    transpiler routes ``@var`` → ``self._var`` (underscore prefix to avoid
    collision with methods). This class's ``__getattr__`` returns ``None``
    for unset ``_``-prefixed attributes, matching Ruby semantics.

    Non-instance-variable lookups (methods, dunders) raise ``AttributeError``
    normally so real bugs aren't masked.
    """

    def __setattr__(self, name: str, value: Any) -> None:
        """Route non-underscore names to ``_`` prefix; underscore as-is.

        If a ``set_<name>`` method exists (from a Ruby ``def name=`` setter),
        call it instead — Ruby setter semantics.
        """
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        else:
            setter = "set_" + name
            if hasattr(type(self), setter):
                getattr(self, setter)(value)
            else:
                object.__setattr__(self, "_" + name, value)

    def __getattr__(self, name: str) -> Any:
        # Only instance variables (transpiled as _var) default to nil.
        # Dunders and non-underscore names are real attribute errors.
        if name.startswith("_") and not name.startswith("__"):
            return None
        # Delegate to other __getattr__ in MRO (e.g. Renderable.__getattr__)
        # before raising. RubyObject may precede Renderable in the MRO when a
        # transpiled module is included before an engine class.
        try:
            return super().__getattr__(name)
        except AttributeError:
            pass
        raise AttributeError(
            f"{type(self).__name__!r} object has no attribute {name!r}"
        )

    def method(self, name: str) -> Any:
        """Ruby ``Object#method`` — returns a callable bound method by name.

        Returns a :class:`_RubyMethod` wrapper so Ruby's ``.call`` / ``.()``
        / ``===`` idioms work on the result.
        """
        return _RubyMethod(getattr(self, name))

    def send(self, name: str, *args: Any, **kwargs: Any) -> Any:
        """Ruby ``Object#send`` — calls the method by name with args."""
        return getattr(self, name)(*args, **kwargs)

    def __send__(self, name: str, *args: Any, **kwargs: Any) -> Any:
        """Ruby ``Object#__send__`` — alias for ``send``."""
        return self.send(name, *args, **kwargs)

    def respond_to_is(self, name: str, *args: Any) -> bool:
        """Ruby ``Object#respond_to?`` — checks if the object has a method."""
        return hasattr(self, name)

    def class_(self) -> type:
        """Ruby ``Object#class`` — returns the class."""
        return type(self)

    def is_a_is(self, cls: type) -> bool:
        """Ruby ``Object#is_a?`` — isinstance check."""
        return isinstance(self, cls)

    def kind_of_is(self, cls: type) -> bool:
        """Ruby ``Object#kind_of?`` — alias for ``is_a?``."""
        return isinstance(self, cls)

    def instance_of_is(self, cls: type) -> bool:
        """Ruby ``Object#instance_of?`` — exact type check."""
        return type(self) is cls

    def nil_is(self) -> bool:
        """Ruby ``Object#nil?`` — always false for non-nil objects."""
        return False

    def to_s(self) -> str:
        """Ruby ``Object#to_s`` — string representation."""
        return str(self)

    def inspect(self) -> str:
        """Ruby ``Object#inspect`` — debug representation."""
        return repr(self)

    def dup(self) -> "RubyObject":
        """Ruby ``Object#dup`` — shallow copy."""
        import copy

        return copy.copy(self)

    def clone(self) -> "RubyObject":
        """Ruby ``Object#clone`` — shallow copy (same as dup here)."""
        return self.dup()

    def freeze(self) -> "RubyObject":
        """Ruby ``Object#freeze`` — no-op (Python has no freeze)."""
        return self

    def frozen_is(self) -> bool:
        """Ruby ``Object#frozen?`` — always false (no freeze support)."""
        return False

    def equal_is(self, other: Any) -> bool:
        """Ruby ``Object#equal?`` — identity check."""
        return self is other

    def instance_variable_get(self, name: str) -> Any:
        """Ruby ``Object#instance_variable_get`` — get ``@var`` by name."""
        attr = name.lstrip("@")
        return getattr(self, f"_{attr}", None)

    def instance_variable_set(self, name: str, value: Any) -> Any:
        """Ruby ``Object#instance_variable_set`` — set ``@var`` by name."""
        attr = name.lstrip("@")
        setattr(self, f"_{attr}", value)
        return value

    def instance_variables(self) -> list:
        """Ruby ``Object#instance_variables`` — list of ``@var`` names."""
        return [
            f"@{k[1:]}"
            for k in self.__dict__
            if k.startswith("_") and not k.startswith("__")
        ]


def Struct(*fields: str) -> type:
    """Ruby ``Struct.new(:a, :b)`` → a class with ``a``, ``b`` read/write accessors.

    Instances accept positional args in order; missing args default to ``None``.

    Members are stored in ``_data`` and exposed so that BOTH ``info.params``
    (Ruby method call, transpiled to ``info.params()``) and ``info.params = x``
    work: ``__getattr__`` returns a zero-arg callable yielding the value (so
    ``info.params()`` returns the value), and ``__setattr__`` stores the value.
    """

    class _StructInstance:
        __slots__ = ("_data",)

        def __init__(self, *args: Any) -> None:
            object.__setattr__(self, "_data", {})
            for i, f in enumerate(fields):
                self._data[f] = args[i] if i < len(args) else None

        def __getattr__(self, name: str) -> Any:
            if name in self._data:
                v = self._data[name]
                return lambda: v
            raise AttributeError(name)

        def __setattr__(self, name: str, value: Any) -> None:
            if name in fields:
                self._data[name] = value
            else:
                object.__setattr__(self, name, value)

        def __repr__(self) -> str:
            return "(" + ", ".join(f"{f}={self._data[f]!r}" for f in fields) + ")"

    return _StructInstance
