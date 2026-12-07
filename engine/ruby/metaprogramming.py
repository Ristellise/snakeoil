"""Ruby metaprogramming constructs: ``_classmethod``, module placeholders, ``Struct``.

* ``_classmethod`` — a ``classmethod`` subclass that is also directly callable
  at class body level (Ruby ``def self.m`` can be called bare in the class body).
* ``Enumerable``/``Comparable``/``Kernel``/``Singleton`` — no-op placeholder
  modules (scripts may ``include`` or reference them).
* ``Struct`` — Ruby ``Struct.new(:a, :b)`` returns a class with named accessors."""

from __future__ import annotations

import sys
from typing import Any

from .mixins import Comparable, Enumerable, Kernel, Singleton, Struct  # noqa: F401

_OBJECT_INCLUDED_MODULES: list[type] = []


def _accepts_setter_arg(raw: Any) -> bool:
    """True iff class-dict entry *raw* can be called as a 1-arg setter ``(self, value)``.

    Distinguishes Ruby ``def x=(v)`` (transpiled as ``def set_x(self, v)``) from
    unrelated 0-arg or multi-arg Ruby methods literally named ``def set_x``.
    """
    fn = getattr(raw, "__func__", raw)
    code = getattr(fn, "__code__", None)
    if code is None:
        return callable(raw)
    argc = code.co_argcount
    has_varargs = bool(code.co_flags & 0x04)
    min_args = argc - len(getattr(fn, "__defaults__", None) or ())
    return min_args <= 2 and (has_varargs or argc >= 2)


def _remap_bang_is(obj: Any, name: str) -> Any:
    """Remap ``foo_is``/``foo_bang`` → ``foo`` attribute lookup.

    Returns the base attribute if found. Raises :class:`AttributeError` if
    *name* doesn't have a ``_is``/``_bang`` suffix or the base name isn't
    found.

    Call this from ``__getattr__`` as a last-resort fallback so Ruby
    ``foo?``/``foo!`` (transpiled to ``foo_is``/``foo_bang``) resolve to the
    base method ``foo`` without needing a separate ``_is``/``_bang`` def.
    """
    if name.endswith("_is") and len(name) > 3:
        base = name[:-3]
    elif name.endswith("_bang") and len(name) > 5:
        base = name[:-5]
    else:
        raise AttributeError(name)
    return object.__getattribute__(obj, base)


class _DeferredSelfNew:
    """Sentinel emitted for `self.new(*args)` inside a Ruby class body.

    In Python, the class object isn't bound until after the class body executes,
    so `_reopen_class` materializes any `_DeferredSelfNew` class attributes by
    calling `result_cls(*args)` once the class is constructed.
    """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self.args = args
        self.kwargs = kwargs


class _KernelMethod:
    """Callable wrapper for methods added to `module Kernel`.

    Supports both normal calls (`old_common_script("a", "3.30")`) and bare
    0-arg top-level Ruby expressions (`if rgss_version == 3`, `common_version < 3.3`).
    """

    def __init__(self, fn: Any) -> None:
        self._fn = fn

    def _eval0(self) -> Any:
        return self._fn(_KERNEL_MAIN)

    def __get__(self, obj: Any, objtype: Any = None) -> Any:
        target = (
            obj
            if obj is not None
            else (objtype if objtype is not None else _KERNEL_MAIN)
        )
        return lambda *args, **kwargs: self._fn(target, *args, **kwargs)

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        return self._fn(_KERNEL_MAIN, *args, **kwargs)

    def __bool__(self) -> bool:
        v = self._eval0()
        return v is not None and v is not False

    def __eq__(self, other: Any) -> bool:
        return bool(self._eval0() == other)

    def __ne__(self, other: Any) -> bool:
        return bool(self._eval0() != other)

    def __lt__(self, other: Any) -> bool:
        return bool(self._eval0() < other)

    def __le__(self, other: Any) -> bool:
        return bool(self._eval0() <= other)

    def __gt__(self, other: Any) -> bool:
        return bool(self._eval0() > other)

    def __ge__(self, other: Any) -> bool:
        return bool(self._eval0() >= other)

    def __int__(self) -> int:
        return int(self._eval0())

    def __float__(self) -> float:
        return float(self._eval0())

    def __str__(self) -> str:
        return str(self._eval0())


_KERNEL_MAIN: Any = None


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
    # If `_self_ref(...)` created a live stub while executing this class body
    # (e.g. `freeze_all_constants(self)` or `Object.__send__(:include, self)`),
    # merge `new_cls` into that stub in-place so existing references stay live.
    self_ref_stub = new_cls.__dict__.get("_self_ref_stub")
    if isinstance(self_ref_stub, type) and self_ref_stub is not new_cls:
        base_cls = self_ref_stub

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
                "__init_subclass__", "__class__", "__firstlineno__",
                "__static_attributes__", "_self_ref_stub",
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
            # Propagate new methods/attrs onto base_cls, but do not let an
            # auto-generated attr_writer ``set_<name>`` clobber a real Ruby
            # ``def set_<name>`` method already on base_cls.
            if (
                k.startswith("set_")
                and getattr(v, "_is_attr_setter", False)
                and hasattr(base_cls, k)
                and not getattr(getattr(base_cls, k), "_is_attr_setter", False)
            ):
                continue
            if (
                isinstance(v, _classmethod)
                and v._instance_fn is None
                and k in base_cls.__dict__
                and not isinstance(base_cls.__dict__[k], _classmethod)
            ):
                v._instance_fn = base_cls.__dict__[k]
            # If both base_cls and new_cls have a nested class/module with the
            # same name (e.g. ``module SUI; module GALLERY`` reopened across
            # scripts 314 and 315), merge the nested class in place instead of
            # overwriting the earlier opening.
            if (
                isinstance(v, type)
                and k in base_cls.__dict__
                and isinstance(base_cls.__dict__[k], type)
                and getattr(base_cls.__dict__[k], "__name__", None) == v.__name__
            ):
                _reopen_class(v, base_cls.__dict__[k])
                continue
            try:
                type.__setattr__(base_cls, k, v)
            except TypeError:
                # Immutable C builtin type (e.g. Python's `SyntaxError`) cannot be
                # mutated in place; return the subclass `new_cls` instead.
                return new_cls
        # Propagate included modules: add any new base classes from new_cls
        # to base_cls (e.g. from `include Module` in the reopened class).
        existing_bases = set(base_cls.__bases__)
        new_bases_to_add = [
            b for b in new_cls.__bases__ if b is not base_cls and b not in existing_bases
        ]
        if new_bases_to_add:
            try:
                base_cls.__bases__ = tuple(new_bases_to_add) + base_cls.__bases__
            except TypeError:
                # MRO conflict — fall back to copying constants from the
                # included modules directly onto base_cls. This preserves
                # constant access (self.CONST) without MRO issues.
                for nb in new_bases_to_add:
                    for ck, cv in list(vars(nb).items()):
                        if not ck.startswith("__") and not ck.startswith("_base_"):
                            if not hasattr(base_cls, ck):
                                setattr(base_cls, ck, cv)
        result_cls = base_cls
    else:
        result_cls = new_cls

    # Materialize any `self.new(...)` class-body assignments (e.g. `@@instance = self.new`)
    for k, v in list(vars(result_cls).items()):
        if isinstance(v, _DeferredSelfNew):
            setattr(result_cls, k, result_cls(*v.args, **v.kwargs))

    # When Ruby reopens `module Kernel`, propagate new methods & constants onto
    # RubyObject AND expose them in the caller's global namespace so top-level
    # scripts can call them bare (e.g. `rgss_version`, `RGSS`, `common_version`).
    if result_cls is Kernel:
        global _KERNEL_MAIN
        if _KERNEL_MAIN is None:
            _KERNEL_MAIN = RubyObject()
        try:
            caller_globals = sys._getframe(1).f_globals
        except Exception:
            caller_globals = None
        # First pass: propagate methods so constant initializers can call them.
        for k, v in list(vars(new_cls).items()):
            if k.startswith("__") or k.startswith("_base_") or k == "_self_ref_stub":
                continue
            if callable(v) and not (k and k[0].isupper()):
                km = _KernelMethod(v)
                if not hasattr(RubyObject, k):
                    setattr(RubyObject, k, km)
                if caller_globals is not None:
                    caller_globals[k] = km
        # Second pass: propagate constants (evaluating `CONST = kernel_method`
        # where class-body resolution bound the unbound function directly).
        for k, v in list(vars(new_cls).items()):
            if not k or k.startswith("_") or not k[0].isupper():
                continue
            if callable(v) and not isinstance(v, type):
                try:
                    v = v(_KERNEL_MAIN)
                    type.__setattr__(result_cls, k, v)
                except Exception:
                    pass
            if not hasattr(RubyObject, k):
                type.__setattr__(RubyObject, k, v)
            if caller_globals is not None:
                caller_globals[k] = v

    return result_cls


class _classmethod(classmethod):
    """A ``classmethod`` that is also directly callable and preserves same-named
    instance methods.

    In Ruby, ``def foo`` (instance method) and ``def self.foo`` (singleton/class
    method) live in separate method tables and can coexist on the same class
    (e.g. ``Scene_CgGallery#start`` vs ``Scene_CgGallery.start``). In Python
    they share the class namespace. Passing the prior instance method via
    ``@_classmethod(locals().get('foo'))`` stores it on ``_instance_fn`` and
    dispatches to it when accessed on an instance (``instance is not None``),
    while class-level access (``instance is None``) dispatches to the
    classmethod.
    """

    def __init__(self, func: Any = None, *, prior: Any = None) -> None:
        if func is not None:
            super().__init__(func)
        self._instance_fn = prior

    def __new__(cls, func: Any = None, *, prior: Any = None) -> Any:
        if func is None:
            def _decorator(real_func: Any) -> _classmethod:
                inst = super(_classmethod, cls).__new__(cls, real_func)
                inst.__init__(real_func, prior=prior)
                return inst

            return _decorator
        inst = super().__new__(cls, func)
        return inst

    def __get__(self, instance: Any, owner: type | None = None) -> Any:
        if instance is not None:
            if self._instance_fn is not None:
                return self._instance_fn.__get__(instance, owner)
            # Search superclass MRO for an instance method of the same name
            if owner is not None:
                fname = self.__func__.__name__
                for base in owner.__mro__[1:]:
                    if fname in base.__dict__:
                        attr = base.__dict__[fname]
                        if not isinstance(attr, (_classmethod, classmethod)):
                            return attr.__get__(instance, owner)
        return super().__get__(instance, owner)

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        caller_locals = sys._getframe(1).f_locals
        cls = type("_cls", (object,), dict(caller_locals))
        res = self.__func__(cls, *args, **kwargs)
        for k, v in list(vars(cls).items()):
            if not k.startswith("__") and k not in caller_locals:
                caller_locals[k] = v
        return res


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

    def to_proc(self) -> _RubyMethod:
        return self

    def __getitem__(self, key: Any) -> Any:
        if isinstance(key, tuple):
            return self._fn(*key)
        return self._fn(key)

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

    def instance_variable_get(cls, name: str) -> Any:
        attr = str(name).lstrip("@")
        return getattr(cls, f"_{attr}", None)

    def instance_variable_set(cls, name: str, value: Any) -> Any:
        attr = str(name).lstrip("@")
        setattr(cls, f"_{attr}", value)
        return value

    def instance_variables(cls) -> Any:
        from .array import Array
        from .string import RubyString

        return Array([
            RubyString(f"@{k[1:]}")
            for k in cls.__dict__
            if k.startswith("_") and not k.startswith("__")
        ])

    def send(cls, name: str, *args: Any, **kwargs: Any) -> Any:
        from engine.transpiler.util import sanitize_name

        return getattr(cls, sanitize_name(str(name)))(*args, **kwargs)

    def __send__(cls, name: str, *args: Any, **kwargs: Any) -> Any:
        return cls.send(name, *args, **kwargs)

    def respond_to(cls, name: str, *args: Any) -> bool:
        from engine.transpiler.util import sanitize_name

        return hasattr(cls, sanitize_name(str(name)))

    def nil(cls) -> bool:
        return False

    def is_a(cls, other: type) -> bool:
        return isinstance(cls, other)

    def kind_of(cls, other: type) -> bool:
        return isinstance(cls, other)

    def method_defined(cls, name: Any, inherit: bool = True) -> bool:
        from engine.transpiler.util import sanitize_name

        sname = sanitize_name(str(name))
        if not inherit:
            return sname in cls.__dict__
        return hasattr(cls, sname)

    public_method_defined = method_defined
    private_method_defined = method_defined
    protected_method_defined = method_defined

    def constants(cls, inherit: bool = True) -> Any:
        """Ruby ``Module#constants`` — Array of constant names (symbols/strings)."""
        from .array import Array

        seen: set[str] = set()
        out: list[str] = []
        classes = cls.__mro__ if inherit else (cls,)
        for klass in classes:
            if klass is object or klass is RubyObject:
                continue
            for k in klass.__dict__:
                if k and k[0].isupper() and not k.startswith("_") and k not in seen:
                    seen.add(k)
                    out.append(k)
        return Array(out)

    def include(cls, *mods: type) -> type:
        """Ruby ``Module#include`` — mix module methods and constants into ``cls``."""
        import sys

        caller_globals = None
        try:
            f = sys._getframe(1)
            while f is not None and f.f_globals is globals():
                f = f.f_back
            if f is not None:
                caller_globals = f.f_globals
        except Exception:
            caller_globals = None
        for mod in reversed(mods):
            if not isinstance(mod, type):
                continue
            if cls is RubyObject:
                if mod not in _OBJECT_INCLUDED_MODULES:
                    _OBJECT_INCLUDED_MODULES.append(mod)
            for k, v in list(vars(mod).items()):
                if k.startswith("__") or k.startswith("_base_") or k == "_self_ref_stub":
                    continue
                if not hasattr(cls, k):
                    try:
                        type.__setattr__(cls, k, v)
                    except TypeError:
                        pass
                if (
                    cls is RubyObject
                    and caller_globals is not None
                    and k
                    and k[0].isupper()
                ):
                    caller_globals[k] = v
        return cls

    def freeze(cls) -> type:
        return cls

    def frozen(cls) -> bool:
        return False

    def superclass(cls) -> type | None:
        """Ruby ``Class#superclass`` — direct Ruby superclass, or ``None`` at root."""
        if cls is RubyObject:
            return None
        for base in cls.__bases__:
            if base is not object:
                return base
        return RubyObject

    def name(cls) -> Any:
        """Ruby ``Module#name`` — class/module name as a ``RubyString``."""
        from .string import RubyString

        return RubyString(cls.__name__.replace("__", "::"))

    def untaint(cls) -> type:
        """Ruby ``Object#untaint`` on class/module objects — no-op returning cls."""
        return cls

    def taint(cls) -> type:
        return cls

    def tainted(cls) -> bool:
        return False

    def __setattr__(cls, name: str, value: Any) -> None:
        """Invoke class/module Ruby setter ``set_<name>`` (from ``def self.x=``) if present."""
        if not name.startswith("_") and not isinstance(
            value, (classmethod, staticmethod, property)
        ):
            existing = cls.__dict__.get(name)
            if isinstance(existing, property) and hasattr(existing, "_key"):
                type.__setattr__(cls, existing._key, value)
                return
            setter = "set_" + name
            for klass in cls.__mro__:
                raw_setter = klass.__dict__.get(setter)
                if raw_setter is not None and _accepts_setter_arg(raw_setter):
                    method = raw_setter.__get__(None, cls) if hasattr(raw_setter, "__get__") else raw_setter
                    if callable(method):
                        method(value)
                        return
        type.__setattr__(cls, name, value)

    def __getattr__(cls, name: str) -> Any:
        """Return ``None`` for unset class/module ivars (``@var``/``@@var``) and remap ``?``/``!``."""
        if name.startswith("cls_") or (name.startswith("_") and not name.startswith("__")):
            return None
        rgss_props = getattr(cls, "_RGSS_PROPS", None)
        if rgss_props:
            if name in rgss_props:
                slot = "_rgss_" + name

                def _rgss_getter(self: Any, _slot: str = slot) -> Any:
                    from .callable_value import _make_callable

                    return _make_callable(object.__getattribute__(self, _slot))

                return _rgss_getter
            if name.startswith("set_") and name[4:] in rgss_props:
                slot = "_rgss_" + name[4:]

                def _rgss_setter(self: Any, value: Any, _slot: str = slot) -> None:
                    object.__setattr__(self, _slot, value)

                return _rgss_setter
        if name.endswith("_is") and len(name) > 3:
            base = name[:-3]
        elif name.endswith("_bang") and len(name) > 5:
            base = name[:-5]
        else:
            raise AttributeError(name)
        return type.__getattribute__(cls, base)

    def __getitem__(cls, key: Any) -> Any:
        for klass in cls.__mro__:
            if "__getitem__" in klass.__dict__:
                return cls.__getitem__(key)
        raise TypeError(f"type {cls.__name__!r} is not subscriptable")

    def __setitem__(cls, key: Any, value: Any) -> None:
        for klass in cls.__mro__:
            if "__setitem__" in klass.__dict__:
                cls.__setitem__(key, value)
                return
        raise TypeError(f"type {cls.__name__!r} does not support item assignment")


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

        If a ``set_<name>`` method exists (from a Ruby ``def name=`` setter or
        ``alias _foo= bar=``), call it instead — Ruby setter semantics.
        """
        if name.startswith("cls_"):
            cls = self if isinstance(self, type) else type(self)
            for klass in cls.__mro__:
                if name in klass.__dict__:
                    setattr(klass, name, value)
                    return
            setattr(cls, name, value)
            return
        if not name.startswith("__"):
            # If a property descriptor (from attr_accessor/attr_writer) exists
            # on the class and there is no custom ``def name=`` override, use
            # the property descriptor directly.
            cls = type(self)
            for klass in cls.__mro__:
                setter = "set_" + name
                raw_setter = klass.__dict__.get(setter)
                if (
                    raw_setter is not None
                    and not getattr(raw_setter, "_is_attr_setter", False)
                    and _accepts_setter_arg(raw_setter)
                ):
                    method = raw_setter.__get__(self, cls) if hasattr(raw_setter, "__get__") else raw_setter
                    if callable(method):
                        method(value)
                        return
                if name in klass.__dict__ and isinstance(klass.__dict__[name], property):
                    object.__setattr__(self, name, value)
                    return
                if raw_setter is not None and _accepts_setter_arg(raw_setter):
                    method = raw_setter.__get__(self, cls) if hasattr(raw_setter, "__get__") else raw_setter
                    if callable(method):
                        method(value)
                        return
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        else:
            object.__setattr__(self, "_" + name, value)

    def __getattr__(self, name: str) -> Any:
        # Only instance variables (transpiled as _var) and class variables
        # (transpiled as cls_var) default to nil.
        if (name.startswith("_") and not name.startswith("__")) or name.startswith("cls_"):
            return None
        # Delegate to other __getattr__ in MRO (e.g. Renderable.__getattr__)
        # before raising. RubyObject may precede Renderable in the MRO when a
        # transpiled module is included before an engine class.
        try:
            return super().__getattr__(name)
        except AttributeError:
            pass
        # Fallback: remap foo_is/foo_bang → foo (Ruby ?/! suffixes).
        return _remap_bang_is(self, name)

    def __call__(self, *args: Any, **kwargs: Any) -> RubyObject:
        """Make instances callable, returning self.

        The transpiler adds ``()`` to every attribute read (``obj.attr`` →
        ``obj.attr()``). For object-valued attributes (e.g. an RPG data class
        holding a ``Damage`` instance), the property returns the instance and
        the ``()`` must not fail — it returns self, matching the marshal
        ``RubyObject`` (``_ruby_object_call``). This also makes
        ``_make_callable``'s ``callable(value)`` check pass for objects so they
        pass through unwrapped.
        """
        return self

    def _dual_method(fn: Any) -> Any:
        """Make a RubyObject method callable on both instances and classes/modules."""
        return _classmethod(fn, prior=fn)

    @_dual_method
    def object_id(self) -> int:
        """Ruby ``Object#object_id`` — unique integer identity."""
        return id(self)

    @_dual_method
    def method(self, name: str) -> Any:
        """Ruby ``Object#method`` — returns a callable bound method by name."""
        from engine.transpiler.util import sanitize_name

        return _RubyMethod(getattr(self, sanitize_name(str(name))))

    @_dual_method
    def send(self, name: str, *args: Any, **kwargs: Any) -> Any:
        """Ruby ``Object#send`` — calls the method by name with args."""
        from engine.transpiler.util import sanitize_name

        return getattr(self, sanitize_name(str(name)))(*args, **kwargs)

    @_dual_method
    def __send__(self, name: str, *args: Any, **kwargs: Any) -> Any:
        """Ruby ``Object#__send__`` — alias for ``send``."""
        return self.send(name, *args, **kwargs)

    @_dual_method
    def respond_to(self, name: str, *args: Any) -> bool:
        """Ruby ``Object#respond_to?`` — checks if the object has a method."""
        from engine.transpiler.util import sanitize_name

        return hasattr(self, sanitize_name(str(name)))

    def class_(self) -> type:
        """Ruby ``Object#class`` — returns the class."""
        return type(self)

    @_dual_method
    def is_a(self, cls: type) -> bool:
        """Ruby ``Object#is_a?`` — isinstance check."""
        return isinstance(self, cls)

    @_dual_method
    def kind_of(self, cls: type) -> bool:
        """Ruby ``Object#kind_of?`` — alias for ``is_a?``."""
        return isinstance(self, cls)

    @_dual_method
    def instance_of(self, cls: type) -> bool:
        """Ruby ``Object#instance_of?`` — exact type check."""
        return type(self) is cls

    @_dual_method
    def nil(self) -> bool:
        """Ruby ``Object#nil?`` — always false for non-nil objects."""
        return False

    def to_s(self) -> str:
        """Ruby ``Object#to_s`` — string representation."""
        return str(self)

    def inspect(self) -> str:
        """Ruby ``Object#inspect`` — debug representation."""
        return repr(self)

    def dup(self) -> RubyObject:
        """Ruby ``Object#dup`` — shallow copy."""
        import copy

        return copy.copy(self)

    def clone(self) -> RubyObject:
        """Ruby ``Object#clone`` — shallow copy (same as dup here)."""
        return self.dup()

    @_dual_method
    def freeze(self) -> RubyObject:
        """Ruby ``Object#freeze`` — no-op (Python has no freeze)."""
        return self

    @_dual_method
    def frozen(self) -> bool:
        """Ruby ``Object#frozen?`` — always false (no freeze support)."""
        return False

    @_dual_method
    def untaint(self) -> RubyObject:
        """Ruby ``Object#untaint`` — no-op returning self."""
        return self

    @_dual_method
    def taint(self) -> RubyObject:
        """Ruby ``Object#taint`` — no-op returning self."""
        return self

    @_dual_method
    def tainted(self) -> bool:
        """Ruby ``Object#tainted?`` — always false."""
        return False

    @_dual_method
    def public_methods(self, all: bool = True) -> Any:
        """Ruby 1.9 ``Object#public_methods`` — returns Array of Symbol (plain str)."""
        from .array import Array

        classes = type(self).__mro__ if all else (type(self),)
        seen: set[str] = set()
        out: list[str] = []
        for klass in classes:
            if klass is object:
                continue
            for k, v in klass.__dict__.items():
                if not k.startswith("_") and callable(v) and k not in seen:
                    seen.add(k)
                    out.append(k)
        return Array(out)

    @_dual_method
    def equal(self, other: Any) -> bool:
        """Ruby ``Object#equal?`` — identity check."""
        return self is other

    @_dual_method
    def instance_variable_get(self, name: str) -> Any:
        """Ruby ``Object#instance_variable_get`` — get ``@var`` by name."""
        attr = str(name).lstrip("@")
        return getattr(self, f"_{attr}", None)

    @_dual_method
    def instance_variable_set(self, name: str, value: Any) -> Any:
        """Ruby ``Object#instance_variable_set`` — set ``@var`` by name."""
        attr = str(name).lstrip("@")
        setattr(self, f"_{attr}", value)
        return value

    @_dual_method
    def instance_variables(self) -> list:
        """Ruby ``Object#instance_variables`` — list of ``@var`` names."""
        from .array import Array
        from .string import RubyString

        return Array([
            RubyString(f"@{k[1:]}")
            for k in self.__dict__
            if k.startswith("_") and not k.startswith("__") and not k.startswith("_rgss_")
        ])



from .eval_ops import (  # noqa: E402, F401
    _eval_in_context,
    _is_block,
    class_eval,
    define_method,
    instance_eval,
    module_eval,
)
