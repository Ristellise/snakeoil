"""Assignment statement visitors: ``visit_assignment`` and ``visit_operator_assignment``.

Handle ``x = y``, multiple assignment (``a, b = 1, 2``), chained (``a = b = c``),
and ``x op= y`` (``+=``, ``-=``, ``||=``, ``&&=``, etc.). Subscript assignment
routes through ``_aset`` to auto-extend lists (Ruby semantics). Mixed into
``_StatementVisitors``.
"""

from __future__ import annotations

import ast

from tree_sitter import Node


class _AssignmentStatements:
    """Mixin: assignment ``visit_*`` methods for ``SnakeOilTranspiler``."""

    def visit_assignment(self, node: Node) -> ast.stmt:
        """Handle ``x = y``, multiple assignment (``a, b = 1, 2``), and chained (``a = b = c``).

        Subscript assignment (``arr[i] = v``) routes through ``_aset`` to
        auto-extend lists (Ruby semantics).
        """
        left = node.child_by_field_name("left")
        right = node.child_by_field_name("right")

        def finalize_target(t: ast.expr) -> ast.expr:
            """Convert a resolved expression to a store-context assignment target."""
            if isinstance(t, ast.Call) and isinstance(
                t.func, (ast.Attribute, ast.Name)
            ):
                t = t.func
                t.ctx = ast.Store()
            elif isinstance(t, (ast.Attribute, ast.Name)):
                t.ctx = ast.Store()
            return t

        # Multiple assignment: a, b, c = 1, 2, 3  or  @x, @y = @c, @d
        if left and left.type == "left_assignment_list":
            targets: list[ast.expr] = []
            for child in left.children:
                if child.is_named:
                    targets.append(
                        finalize_target(self.resolve_expression(child, is_lhs=True))
                    )
            if right and right.type == "right_assignment_list":
                values = [
                    self.resolve_expression(c) for c in right.children if c.is_named
                ]
                value: ast.expr = ast.Tuple(elts=values, ctx=ast.Load())
            else:
                value = self.resolve_expression(right)
            # Unwrap splat: `x, y, z = *arr` → `x, y, z = arr` (Python auto-unpacks)
            if isinstance(value, ast.Starred):
                value = value.value
            # Ruby trailing-comma single destructure: `a, = expr` extracts first
            # element of Array/tuple (or nil if nil/empty), unlike Python `a, = x`.
            if len(targets) == 1:
                return ast.Assign(
                    targets=[targets[0]],
                    value=ast.Call(
                        func=ast.Name(id="_ruby_unpack_first", ctx=ast.Load()),
                        args=[value],
                        keywords=[],
                    ),
                )
            return ast.Assign(
                targets=[ast.Tuple(elts=targets, ctx=ast.Store())], value=value
            )

        # Chained assignment: a = b = c
        # Also: a = b, c = 1, 2  (right is right_assignment_list with
        # assignment children — Ruby evaluates the inner assignments first)
        if right and right.type == "right_assignment_list":
            # Each named child is either a value or an inner assignment.
            # Resolve inner assignments (they assign as side effects),
            # collect their values into a tuple for the outer target.
            values: list[ast.expr] = []
            for c in right.children:
                if not c.is_named:
                    continue
                values.append(self.resolve_expression(c))
            value = ast.Tuple(elts=values, ctx=ast.Load())
            target = finalize_target(self.resolve_expression(left, is_lhs=True))
            return ast.Assign(targets=[target], value=value)

        if right and right.type == "assignment":
            targets = [finalize_target(self.resolve_expression(left, is_lhs=True))]
            curr = right
            while curr.type == "assignment":
                targets.append(
                    finalize_target(
                        self.resolve_expression(
                            curr.child_by_field_name("left"), is_lhs=True
                        )
                    )
                )
                curr = curr.child_by_field_name("right")
            value = self.resolve_expression(curr)
            return ast.Assign(targets=targets, value=value)

        target = finalize_target(self.resolve_expression(left, is_lhs=True))
        pre_stmts: list[ast.stmt] = []
        if right and right.type == "call" and right.child_by_field_name("block"):
            # If the block can't be represented as a single-expression lambda
            # (e.g. multi-statement body), extract it via visit_call.
            blk = right.child_by_field_name("block")
            if self._block_to_lambda(blk) is None:
                result = self.visit_call(right)
                if isinstance(result, list) and result and isinstance(result[-1], ast.Expr):
                    pre_stmts.extend(result[:-1])
                    value = result[-1].value
                else:
                    value = self.resolve_expression(right)
            else:
                value = self.resolve_expression(right)
        else:
            value = self.resolve_expression(right)
        # Unwrap splat: `x, y, z = *arr` → `x, y, z = arr` (Python auto-unpacks)
        if isinstance(value, ast.Starred):
            value = value.value
        # Subscript assignment (arr[i] = v): use _aset to auto-extend lists
        if isinstance(target, ast.Subscript):
            assign_stmt: ast.stmt = ast.Expr(
                value=ast.Call(
                    func=ast.Name(id="_aset", ctx=ast.Load()),
                    args=[target.value, target.slice, value],
                    keywords=[],
                )
            )
        else:
            assign_stmt = ast.Assign(targets=[target], value=value)
        return [*pre_stmts, assign_stmt] if pre_stmts else assign_stmt

    def visit_operator_assignment(self, node: Node) -> ast.stmt:
        """Handle ``x op= y`` (``+=``, ``-=``, ``||=``, ``&&=``, etc.).

        ``||=`` and ``&&=`` are logical (wrap in try/except for undefined var safety).
        Arithmetic ops (``+=``, ``-=``, etc.) produce ``ast.AugAssign``.
        """
        left = node.child_by_field_name("left")
        right = node.child_by_field_name("right")
        op_text = self.get_text(node.child_by_field_name("operator"))
        target = self.resolve_expression(left, is_lhs=True)
        value = self.resolve_expression(right)

        # If target is a Call (like self.foo()), convert it to attribute assignment
        # Ruby: self.foo += 1 means self.foo = self.foo + 1
        if isinstance(target, ast.Call) and isinstance(target.func, ast.Attribute):
            attr = target.func
            attr.ctx = ast.Store()
            target = attr
        elif isinstance(target, ast.Call) and isinstance(target.func, ast.Name):
            name = target.func
            name.ctx = ast.Store()
            target = name

        # ||= and &&= are logical, not arithmetic. Wrap in try/except so a
        # failed read (undefined var/attr) falls back to the RHS value.
        # Subscript targets (``arr[i] ||= x``) route through ``_aset`` so the
        # list auto-extends on the write (matching visit_assignment); a plain
        # ``__setitem__`` would raise IndexError on an out-of-range index.
        def make_assign(tgt: ast.expr, val: ast.expr) -> ast.stmt:
            if isinstance(tgt, ast.Subscript):
                return ast.Expr(
                    value=ast.Call(
                        func=ast.Name(id="_aset", ctx=ast.Load()),
                        args=[tgt.value, tgt.slice, val],
                        keywords=[],
                    )
                )
            return ast.Assign(targets=[tgt], value=val)

        if op_text == "||=":
            read = self.resolve_expression(left, is_lhs=False)
            try_body = [
                make_assign(
                    target,
                    ast.IfExp(
                        test=ast.Call(
                            func=ast.Name(id="_ruby_truthy", ctx=ast.Load()),
                            args=[read],
                            keywords=[],
                        ),
                        body=read,
                        orelse=value,
                    ),
                )
            ]
            except_body = [make_assign(target, value)]
            return ast.Try(
                body=try_body,
                handlers=[
                    ast.ExceptHandler(
                        type=ast.Name(id="Exception", ctx=ast.Load()),
                        name=None,
                        body=except_body,
                    )
                ],
                orelse=[],
                finalbody=[],
            )
        if op_text == "&&=":
            read = self.resolve_expression(left, is_lhs=False)
            try_body = [
                make_assign(
                    target,
                    ast.IfExp(
                        test=ast.Call(
                            func=ast.Name(id="_ruby_truthy", ctx=ast.Load()),
                            args=[read],
                            keywords=[],
                        ),
                        body=value,
                        orelse=read,
                    ),
                )
            ]
            except_body = [
                make_assign(target, ast.Constant(value=None))
            ]
            return ast.Try(
                body=try_body,
                handlers=[
                    ast.ExceptHandler(
                        type=ast.Name(id="Exception", ctx=ast.Load()),
                        name=None,
                        body=except_body,
                    )
                ],
                orelse=[],
                finalbody=[],
            )

        if op_text == "/=":
            # Ruby Integer/Integer → floor division; route to _ruby_div
            read = self.resolve_expression(left, is_lhs=False)
            return ast.Assign(
                targets=[target],
                value=ast.Call(
                    func=ast.Name(id="_ruby_div", ctx=ast.Load()),
                    args=[read, value],
                    keywords=[],
                ),
            )
        op_map: dict[str, type[ast.AST]] = {
            "+=": ast.Add,
            "-=": ast.Sub,
            "*=": ast.Mult,
            "%=": ast.Mod,
            "**=": ast.Pow,
            "|=": ast.BitOr,
            "&=": ast.BitAnd,
            "^=": ast.BitXor,
            "<<=": ast.LShift,
            ">>=": ast.RShift,
        }
        op_class = op_map.get(op_text, ast.Add)
        # Ruby ``obj.prop += rhs`` calls the getter ``obj.prop()`` and passes
        # the result to the setter ``obj.prop = ...`` (not raw Python AugAssign,
        # which would try to add to a bound method object).
        if (
            isinstance(target, ast.Attribute)
            and left is not None
            and left.type == "call"
        ):
            read = self.resolve_expression(left, is_lhs=False)
            return make_assign(target, ast.BinOp(left=read, op=op_class(), right=value))
        return ast.AugAssign(target=target, op=op_class(), value=value)
