"""Ruby attribute macros and module-mixin shims.

``attr_reader``/``attr_writer``/``attr_accessor`` install real property
descriptors on the calling class (via ``sys._getframe``) so that unset
attributes return ``None`` (Ruby nil) instead of raising ``AttributeError``.
``include``/``extend`` are no-op shims.
"""

from __future__ import annotations

import sys
from typing import Any

from .array import Array


def _attr_names(args: tuple[Any, ...]) -> list[str]:
    """Normalize attr names: strip ``:`` prefix and ``?``/``=`` suffix."""
    names: list[str] = []
    for a in args:
        name = str(a).lstrip(":")
        if name.endswith("?") or name.endswith("="):
            name = name[:-1]
        names.append(name)
    return names


def _install_in_caller(names: list[str], reader: bool, writer: bool) -> None:
    """Install property descriptors in the caller's class namespace.

    All attrs create read/write properties. The transpiler routes ``@var``
    to ``self._var`` (underscore prefix), so properties read/write the
    ``_var`` key in ``__dict__``. Unset attributes return ``None`` (Ruby nil).
    """
    cls_dict = sys._getframe(2).f_locals
    for name in names:
        cls_dict[name] = _make_accessor(name)


def _make_reader(name: str) -> Any:
    """Create a read-only property returning ``None`` for unset attrs.

    Wraps via ``_make_callable`` so ``self.attr()`` returns a callable wrapper.
    """
    key = "_" + name

    def getter(self: Any) -> Any:
        from engine.rgss.functions import _make_callable

        return _make_callable(self.__dict__.get(key))

    return property(getter)


def _make_writer(name: str) -> Any:
    """Create a setter property."""
    key = "_" + name

    def setter(self: Any, value: Any) -> None:
        self.__dict__[key] = value

    return property(None, setter)


def _make_accessor(name: str) -> Any:
    """Create a read/write property returning ``None`` for unset attrs.

    The getter wraps the value via ``_make_callable`` so that the transpiler's
    ``()`` call (``self.attr()``) returns a callable wrapper with Ruby methods.
    """
    key = "_" + name

    def getter(self: Any) -> Any:
        from engine.rgss.functions import _make_callable

        return _make_callable(self.__dict__.get(key))

    def setter(self: Any, value: Any) -> None:
        self.__dict__[key] = value

    return property(getter, setter)


def attr_reader(*args: Any) -> None:
    """Ruby ``attr_reader`` — install read-only properties."""
    _install_in_caller(_attr_names(args), reader=True, writer=False)


def attr_writer(*args: Any) -> None:
    """Ruby ``attr_writer`` — install write properties."""
    _install_in_caller(_attr_names(args), reader=False, writer=True)


def attr_accessor(*args: Any) -> None:
    """Ruby ``attr_accessor`` — install read/write properties."""
    _install_in_caller(_attr_names(args), reader=True, writer=True)


def attr(*args: Any) -> None:
    """Ruby ``Module#attr`` — no-op.

    ``attr(:name)`` == ``attr_reader(:name)``;
    ``attr(:name, true)`` == ``attr_accessor(:name)``.
    All are no-ops here (attributes are accessed via __dict__/getattr dynamically).
    """
    pass


def _instance_methods(cls: type, include_inherited: bool = True) -> "Array":
    """Ruby ``Module#instance_methods`` — returns an Array of method-name strings.

    With ``include_inherited=False``, only methods defined directly on *cls*
    (not inherited) are returned.
    """
    if include_inherited:
        names: set[str] = set()
        for k in dir(cls):
            if not k.startswith("__") or k in ("__init__",):
                names.add(k)
        return Array(names)
    else:
        own: set[str] = set()
        for k, v in vars(cls).items():
            if callable(v) and not k.startswith("_"):
                own.add(k)
        return Array(own)


class _IncludeApplier:
    """Descriptor that applies included modules to ``__bases__`` after class creation.

    Stored in the class dict by ``include()``. Python calls ``__set_name__``
    after the class is created, at which point we can modify ``__bases__`` to
    insert the module into the MRO (so ``super()`` goes through it).
    """

    def __init__(self, modules: list[type]) -> None:
        self._modules = modules

    def __set_name__(self, owner: type, name: str) -> None:
        for module in self._modules:
            added = False
            try:
                if module not in owner.__bases__:
                    # If the class defines __init__ itself, put module BEFORE
                    # existing bases so super() goes through the module.
                    # If not, put module AFTER so the base's __init__ is found.
                    if "__init__" in owner.__dict__:
                        owner.__bases__ = (module,) + owner.__bases__
                    else:
                        owner.__bases__ = owner.__bases__ + (module,)
                    added = True
            except TypeError:
                pass
            if not added:
                # MRO conflict — copy methods/constants from module to owner
                # so self.METHOD and self.CONST still work.
                for mk, mv in list(vars(module).items()):
                    if not mk.startswith("__") and not mk.startswith("_base_"):
                        if not hasattr(owner, mk):
                            setattr(owner, mk, mv)
        try:
            delattr(owner, name)
        except AttributeError:
            pass


def include(*module_fns: Any) -> None:
    """Ruby ``include`` — insert modules into the class's MRO.

    Called at class body level. Each arg is a lambda (wrapped by the transpiler)
    that evaluates to a module class. Modules are added to ``__bases__`` via
    ``_IncludeApplier.__set_name__`` (called after class creation) so ``super()``
    goes through them and method resolution works via Python's MRO.
    """
    try:
        cls_dict = sys._getframe(1).f_locals
        modules: list[type] = []
        for fn in module_fns:
            try:
                module = fn()
            except Exception:
                continue
            if not isinstance(module, type):
                continue
            modules.append(module)
        if modules:
            key = f"_include_applier_{id(modules)}"
            cls_dict[key] = _IncludeApplier(modules)
    except Exception:
        pass


def extend(*module_fns: Any) -> None:
    """Ruby ``extend`` — copy module methods as class methods. Same as include here."""
    try:
        cls_dict = sys._getframe(1).f_locals
        for fn in module_fns:
            try:
                module = fn()
            except Exception:
                continue
            if not isinstance(module, type):
                continue
            for name in dir(module):
                if name.startswith("_"):
                    continue
                if name not in cls_dict:
                    cls_dict[name] = getattr(module, name)
    except Exception:
        pass


def module_function(*args: Any) -> None:
    """Ruby ``module_function`` — makes methods available as module methods. No-op."""
    pass


def alias_method(new_name: str, old_name: str) -> None:
    """Ruby ``alias_method`` — no-op (the transpiler handles alias directly)."""
    pass


def remove_method(*args: Any) -> None:
    """Ruby ``remove_method`` — no-op (Python overrides on redefinition)."""
    pass


def undef_method(*args: Any) -> None:
    """Ruby ``undef_method`` — no-op (Python overrides on redefinition)."""
    pass


def private(*args: Any) -> None:
    """Ruby ``private`` — no-op (Python has no access control)."""
    pass


def protected(*args: Any) -> None:
    """Ruby ``protected`` — no-op (Python has no access control)."""
    pass


def public(*args: Any) -> None:
    """Ruby ``public`` — no-op (Python has no access control)."""
    pass
