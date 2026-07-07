"""SnakeOil RGSS-to-Python transpiler.

Splits a single 1262-line class into focused mixins:
  - ``SnakeOilTranspilerBase`` (``_base.py``): shared state + infrastructure + helpers
  - ``_StatementVisitors`` (``_statements.py``): ``visit_*`` statement methods
  - ``_ExpressionResolver`` (``_expressions.py``): ``resolve_expression``

Combined here as ``SnakeOilTranspiler``. All methods resolve on ``self`` at
runtime, so cross-mixin calls (e.g. ``visit_call`` → ``resolve_expression``)
work naturally.

Run the batch transpiler:  ``python -m engine.transpiler``
"""

from __future__ import annotations

from ._base import SnakeOilTranspilerBase
from ._expressions import _ExpressionResolver
from ._statements import _StatementVisitors

__all__ = ["SnakeOilTranspiler"]


class SnakeOilTranspiler(
    _StatementVisitors, _ExpressionResolver, SnakeOilTranspilerBase
):
    """Ruby-to-Python transpiler.

    Usage::

        from engine.transpiler import SnakeOilTranspiler
        py_code = SnakeOilTranspiler().compile_file("script.rb")

    See ``compile_file`` for details.
    """

    pass
