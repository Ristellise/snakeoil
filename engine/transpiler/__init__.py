"""SnakeOil RGSS-to-Python transpiler.

Splits a single large class into focused mixins across subpackages:

  - ``SnakeOilTranspilerBase`` (``base.py``): shared state + infrastructure +
    helpers (parser + context stacks, ``compile_file``, ``walk``/``visit_default``
    dispatch, ``sanitize_name``, ``get_text``, ``_collect_locals``,
    ``_block_to_lambda``, etc.)
  - ``_StatementVisitors`` (``statements/``): ``visit_*`` statement methods,
    split by category (simple, definitions, assignments, control_flow, blocks)
  - ``_ExpressionResolver`` (``expressions/``): ``resolve_expression`` via a
    ``node.type`` dispatch table (``_dispatch.py``) calling per-type
    ``_resolve_<type>`` handlers (literals, identifiers, operators, calls)

Combined here as ``SnakeOilTranspiler``. All methods resolve on ``self`` at
runtime, so cross-mixin calls (e.g. ``visit_call`` → ``resolve_expression``)
work naturally.

Run the batch transpiler:  ``python -m engine.transpiler``
"""

from __future__ import annotations

from .base import SnakeOilTranspilerBase
from .expressions import _ExpressionResolver
from .statements import _StatementVisitors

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
