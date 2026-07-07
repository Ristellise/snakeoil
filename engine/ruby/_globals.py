"""Ruby global variables (``$var``) container.

The transpiler routes ``$foo`` to ``g.foo`` (an attribute on the singleton
``g``). ``GlobalVars.__getattr__`` returns ``None`` for undefined globals
(matching Ruby's ``nil`` default), and ``__setattr__`` stores the value."""

from __future__ import annotations

from typing import Any


class GlobalVars:
    """A dynamic attribute bag for Ruby global variables.

    Reading an undefined global returns ``None`` (Ruby ``nil``) instead of
    raising ``AttributeError``.
    """

    def __getattr__(self, name: str) -> Any:
        return None

    def __setattr__(self, name: str, value: Any) -> None:
        self.__dict__[name] = value


# Singleton instance — the transpiler emits ``g.<name>`` for ``$<name>``.
g: GlobalVars = GlobalVars()
