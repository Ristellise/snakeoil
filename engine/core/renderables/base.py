"""Base ``Renderable`` class, ``_RGSS_PROPS`` dispatch, and creation-order counter."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from engine.ruby.callable_value import _make_callable
from engine.ruby.metaprogramming import RubyClassMeta, RubyObject

from .. import _state

if TYPE_CHECKING:
    from .viewport import Viewport

_creation_seq: int = 0


def _next_creation_id() -> int:
    """Return a monotonically increasing creation timestamp for RGSS3 z-order."""
    global _creation_seq
    _creation_seq += 1
    return _creation_seq



class Renderable(RubyObject, metaclass=RubyClassMeta):
    """Base class for all renderable objects (Sprite, Plane, Window).

    On creation, registers itself in ``_state._elements``. Subclasses
    implement ``render(renderer)`` to draw themselves.

    The transpiler emits ``obj.attr()`` for reads and ``obj.attr = x`` for
    writes. To support both, non-underscore attribute names are stored with
    an ``_`` prefix (``self.x`` → ``self._x``), and ``__getattr__`` returns
    a callable wrapper so ``obj.attr()`` returns the value. Internal engine
    code accesses attributes via the ``_`` prefix directly.
    """

    _RGSS_PROPS: frozenset[str] = frozenset({
        "viewport", "x", "y", "z", "ox", "oy", "visible", "disposed",
    })

    def __init__(self, viewport: Viewport | None = None) -> None:
        self._rgss_viewport = viewport
        self._rgss_x = 0
        self._rgss_y = 0
        self._rgss_z = 0
        self._rgss_ox = 0
        self._rgss_oy = 0
        self._rgss_visible = True
        self._rgss_disposed = False
        self._creation_id: int = _next_creation_id()
        _state._elements.append(self)

    def object_id(self) -> int:
        """Ruby ``Object#object_id`` — unique integer identity."""
        return id(self)

    def __getattr__(self, name: str) -> Any:
        """Return a callable wrapper for a RGSS property or Ruby attribute.

        RGSS C-struct properties (``_RGSS_PROPS``) live in ``_rgss_<name>`` so
        Ruby subclass ``@ivars`` (``_<name>``) never collide with them.
        Unset instance variables (``_``-prefixed) return ``None`` (Ruby nil).
        """
        if name.startswith("__"):
            raise AttributeError(name)
        if name.startswith("_"):
            # Unset Ruby instance variable → nil
            return None
        if name in type(self)._RGSS_PROPS:
            try:
                return _make_callable(object.__getattribute__(self, "_rgss_" + name))
            except AttributeError:
                pass
        try:
            return _make_callable(object.__getattribute__(self, "_" + name))
        except AttributeError:
            pass
        from engine.ruby.metaprogramming import _remap_bang_is

        return _remap_bang_is(self, name)

    def __setattr__(self, name: str, value: Any) -> None:
        """Route RGSS properties to ``_rgss_`` prefix; Ruby ``@ivars`` as-is.

        If a 1-arg ``set_<name>`` method exists (from a Ruby ``def name=`` setter or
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
            from engine.ruby.metaprogramming import _accepts_setter_arg

            cls = type(self)
            for klass in cls.__mro__:
                setter = "set_" + name
                raw_setter = klass.__dict__.get(setter)
                if (
                    raw_setter is not None
                    and not getattr(raw_setter, "_is_attr_setter", False)
                    and _accepts_setter_arg(raw_setter)
                ):
                    raw_setter.__get__(self, cls)(value)
                    return
                if name in klass.__dict__ and isinstance(klass.__dict__[name], property):
                    object.__setattr__(self, name, value)
                    return
                if raw_setter is not None and _accepts_setter_arg(raw_setter):
                    raw_setter.__get__(self, cls)(value)
                    return
        if name.startswith("_"):
            object.__setattr__(self, name, value)
        elif name in type(self)._RGSS_PROPS:
            object.__setattr__(self, "_rgss_" + name, value)
        else:
            object.__setattr__(self, "_" + name, value)

    def dispose(self) -> None:
        """Mark as disposed and remove from the render list."""
        self._rgss_disposed = True
        if self in _state._elements:
            _state._elements.remove(self)

    # Explicit set_ methods for the standard RGSS attributes. Scripts override
    # ``def x=``/``def y=``/``def viewport=``/etc. and call ``super``; without
    # these, ``super().set_viewport(v)`` fails because the engine uses
    # __setattr__ (not set_ methods) for assignment.
    def set_viewport(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_viewport", value)

    def set_x(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_x", value)

    def set_y(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_y", value)

    def set_z(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_z", value)

    def set_ox(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_ox", value)

    def set_oy(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_oy", value)

    def set_visible(self, value: Any) -> None:
        object.__setattr__(self, "_rgss_visible", value)

    def disposed(self) -> bool:
        """Ruby ``disposed?`` — True if this element has been disposed."""
        return self._rgss_disposed

    def update(self) -> None:
        """Per-frame update — no-op for plain renderables."""
        pass

    def render(self, renderer: Any) -> None:
        """Draw this element. Override in subclasses."""
        pass

    def __call__(self, *a: Any, **k: Any) -> Renderable:
        """Return self so transpiled attribute reads returning a Renderable work."""
        return self


