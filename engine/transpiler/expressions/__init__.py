"""Expression resolver package: ``resolve_expression`` via dispatch table.

Splits the old monolithic ``resolve_expression`` if/elif chain into focused
``_resolve_<type>`` handler mixins, dispatched by ``node.type`` from
``_ExpressionDispatch`` (``_dispatch.py``):

  - ``_ExpressionHelpers`` (``_helpers.py``): ``_case_to_ifexp``,
    ``_ruby_truthy_test``, ``_make_condition``
  - ``_ExpressionDispatch`` (``_dispatch.py``): ``resolve_expression`` entry,
    dispatch table, ``_resolve_fallback``
  - ``_LiteralExpressions`` (``literals.py``): numbers, strings, arrays,
    hashes, regex, symbols, heredocs, booleans, nil
  - ``_IdentifierExpressions`` (``identifiers.py``): identifiers, constants,
    instance/class/global vars, self, super, scope resolution
  - ``_OperatorExpressions`` (``operators.py``): binary/unary ops, assignment
    expressions, ternary, if/unless-as-expression, modifiers, ranges, etc.
  - ``_CallExpressions`` (``calls.py``): method calls, subscripts, splat, yield

Combined here as ``_ExpressionResolver``. All methods resolve on ``self`` at
runtime, so cross-mixin calls (e.g. a handler calling ``self.resolve_expression``
or ``self._make_condition``) work naturally. Mixed into ``SnakeOilTranspiler``.
"""

from __future__ import annotations

from ._dispatch import _ExpressionDispatch
from ._helpers import _ExpressionHelpers
from .calls import _CallExpressions
from .identifiers import _IdentifierExpressions
from .literals import _LiteralExpressions
from .operators import _OperatorExpressions

__all__ = ["_ExpressionResolver"]


class _ExpressionResolver(
    _ExpressionDispatch,
    _ExpressionHelpers,
    _LiteralExpressions,
    _IdentifierExpressions,
    _OperatorExpressions,
    _CallExpressions,
):
    """Mixin: the full expression resolver for ``SnakeOilTranspiler``."""

    pass
