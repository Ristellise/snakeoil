"""Statement visitors package: ``visit_*`` methods that return ``ast.stmt`` nodes.

Splits the old monolithic ``_StatementVisitors`` class into focused mixins by
category:

  - ``_SimpleStatements`` (``simple.py``): trivial wrapper visitors that
    resolve a node as an expression and wrap in ``ast.Expr``
  - ``_DefinitionStatements`` (``definitions.py``): class/module/method/alias
  - ``_AssignmentStatements`` (``assignments.py``): ``=`` and ``op=``
  - ``_ControlFlowStatements`` (``control_flow.py``): if/unless/while/until/
    for/case/begin + modifier forms
  - ``_BlockStatements`` (``blocks.py``): call-with-block, return, break,
    next, rescue_modifier

Combined here as ``_StatementVisitors``. All methods resolve on ``self`` at
runtime, so cross-mixin calls (e.g. ``visit_return`` → ``visit_call``) work
naturally. Mixed into ``SnakeOilTranspiler``.
"""

from __future__ import annotations

from .assignments import _AssignmentStatements
from .blocks import _BlockStatements
from .control_flow import _ControlFlowStatements
from .definitions import _DefinitionStatements
from .simple import _SimpleStatements

__all__ = ["_StatementVisitors"]


class _StatementVisitors(
    _SimpleStatements,
    _DefinitionStatements,
    _AssignmentStatements,
    _ControlFlowStatements,
    _BlockStatements,
):
    """Mixin: the full set of statement ``visit_*`` methods for ``SnakeOilTranspiler``."""

    pass
