"""Call, subscript, splat, and yield handlers.

``_resolve_call`` is the largest handler: method calls with receivers, blocks,
super, block_given?, special method routing, and the assignment-target
(``is_lhs``) form.

The post-receiver special routing is split into two dispatch tables:

* ``_CALL_DISPATCH_PRE``  — routed BEFORE the ``is_lhs`` check (metaprogramming
  no-ops, freeze/dup/clone, include/extend, puts/p, new, class_, nil?, equal?,
  is_a?, instance_methods, defined?, each, times/upto/downto).
* ``_CALL_DISPATCH_POST`` — routed AFTER the ``is_lhs`` check (numeric
  conversions: size, to_s, to_i/to_f, ceil/floor/round/truncate, abs, ...).

The ``is_lhs`` check must sit between the two so that ``b.font.size = 24``
stays an attribute assignment instead of becoming ``len(...) = 24``.

The pure route handlers live as standalone functions in the :mod:`.routes`
subpackage, grouped by Ruby semantics. The dispatch dicts map method-name →
function object and call ``fn(ctx)`` directly. The one non-pure route
(``method_defined?`` — reads ``self.current_class_name`` / ``self._context_stack``)
stays as a method here and is looked up via ``_CALL_METHOD_ROUTES``.

Each route takes a :class:`_CallCtx` and returns ``ast.expr | None``;
``None`` means "condition not met, fall through to the general method call."
Mixed into ``_ExpressionResolver``.
"""

from __future__ import annotations

import ast

from tree_sitter import Node

from .identifiers import _GLOBAL_FUNCS
from .routes import _CallCtx
from .routes.access import route_const_get, route_size, route_to_s
from .routes.construction import route_new
from .routes.iteration import route_each, route_int_iter
from .routes.kernel import route_include_extend, route_p, route_puts
from .routes.metaprogramming import (
    route_defined,
    route_eval,
    route_instance_methods,
)
from .routes.numeric import (
    route_abs,
    route_between,
    route_ceil,
    route_chr,
    route_digits,
    route_divmod,
    route_even,
    route_finite,
    route_floor,
    route_gcd,
    route_nan,
    route_next,
    route_odd,
    route_pow,
    route_pred,
    route_round,
    route_step,
    route_to_a,
    route_to_f,
    route_to_i,
    route_truncate,
    route_zero,
)
from .routes.object import (
    route_class,
    route_dup_clone,
    route_equal,
    route_freeze,
    route_frozen,
    route_is_a,
    route_nil,
)

# Bare-call global functions. This is the identifier-branch ``_GLOBAL_FUNCS``
# MINUS ``select``: a bare ``select(args)`` call inside a method routes to
# ``self.select(args)`` (Window_Selectable#select etc.), whereas a bare
# ``select`` identifier (no call) stays a global (Kernel#select for IO).
# This single-entry difference is intentional and matches the original code.
_CALL_GLOBAL_FUNCS = _GLOBAL_FUNCS - {"select"}


# Method-name -> pure route function, routed BEFORE the is_lhs check.
_CALL_DISPATCH_PRE: dict[str, object] = {
    "instance_eval": route_eval,
    "class_eval": route_eval,
    "module_eval": route_eval,
    "define_method": route_eval,
    "freeze": route_freeze,
    "frozen_is": route_frozen,
    "dup": route_dup_clone,
    "clone": route_dup_clone,
    "include": route_include_extend,
    "extend": route_include_extend,
    "puts": route_puts,
    "p": route_p,
    "new": route_new,
    "class_": route_class,
    "nil_is": route_nil,
    "equal_is": route_equal,
    "is_a_is": route_is_a,
    "kind_of_is": route_is_a,
    "instance_of_is": route_is_a,
    "instance_methods": route_instance_methods,
    "defined_is": route_defined,
    "each": route_each,
    "times": route_int_iter,
    "upto": route_int_iter,
    "downto": route_int_iter,
}

# Method-name -> method name (on self), routed BEFORE the is_lhs check.
# These are the non-pure routes that need transpiler state.
_CALL_METHOD_ROUTES: dict[str, str] = {
    "method_defined_is": "_route_method_defined",
    "public_method_defined_is": "_route_method_defined",
    "private_method_defined_is": "_route_method_defined",
    "protected_method_defined_is": "_route_method_defined",
}

# Method-name -> pure route function, routed AFTER the is_lhs check
# (numeric conversions). is_lhs must come first so ``b.font.size = 24`` stays
# an attribute assignment, not ``len(b.font) = 24``.
_CALL_DISPATCH_POST: dict[str, object] = {
    "size": route_size,
    "to_s": route_to_s,
    "to_a": route_to_a,
    "zero_is": route_zero,
    "even_is": route_even,
    "odd_is": route_odd,
    "between_is": route_between,
    "to_i": route_to_i,
    "to_f": route_to_f,
    "next": route_next,
    "succ": route_next,
    "pred": route_pred,
    "chr": route_chr,
    "gcd": route_gcd,
    "digits": route_digits,
    "divmod": route_divmod,
    "pow": route_pow,
    "finite_is": route_finite,
    "nan_is": route_nan,
    "step": route_step,
    "ceil": route_ceil,
    "floor": route_floor,
    "round": route_round,
    "truncate": route_truncate,
    "abs": route_abs,
    "const_get": route_const_get,
}


class _CallExpressions:
    """Mixin: call/subscript/yield ``_resolve_*`` handlers for ``SnakeOilTranspiler``."""

    def _resolve_element_reference(self, node: Node) -> ast.expr:
        is_lhs = self._rx_lhs
        # --- Subscript access (arr[i]) ---
        target_node = node.child_by_field_name("object")
        target = self.resolve_expression(target_node)
        # Indices are the named children after the object
        named_children = [c for c in node.children if c.is_named]
        idx_nodes = (
            named_children[1:] if target_node is not None else named_children
        )
        if idx_nodes:
            if len(idx_nodes) == 1 and idx_nodes[0].type == "range":
                rng = idx_nodes[0]
                left = self.resolve_expression(rng.children[0])
                right = (
                    self.resolve_expression(rng.children[2])
                    if len(rng.children) > 2
                    else ast.Constant(value=0)
                )
                op = self.get_text(rng.children[1]) if len(rng.children) > 1 else ".."
                slice_node: ast.expr = ast.Call(
                    func=ast.Name(id="_ruby_slice", ctx=ast.Load()),
                    args=[left, right, ast.Constant(value=(op == ".."))],
                    keywords=[],
                )
            else:
                idx_exprs = [self.resolve_expression(c) for c in idx_nodes]
                if len(idx_exprs) == 1:
                    slice_node = idx_exprs[0]
                else:
                    slice_node = ast.Tuple(elts=idx_exprs, ctx=ast.Load())
            if is_lhs:
                return ast.Subscript(
                    value=target,
                    slice=slice_node,
                    ctx=ast.Store(),
                )
            return ast.Call(
                func=ast.Name(id="_aget", ctx=ast.Load()),
                args=[target, slice_node],
                keywords=[],
            )
        return target

    def _resolve_call(self, node: Node) -> ast.expr:
        is_lhs = self._rx_lhs
        block_fn = self._rx_block_fn
        in_method = self._in_method
        # --- Method calls ---
        method_node = node.child_by_field_name("method")
        method_text = self.get_text(method_node)
        method = self.sanitize_name(method_text)
        receiver = node.child_by_field_name("receiver")
        args: list[ast.expr] = []
        args_node = node.child_by_field_name("arguments")
        if args_node:
            for child in args_node.children:
                if child.is_named:
                    args.append(self.resolve_expression(child))

        # --- super(args) → super().<current_method>(args) ---
        # Ruby's super(args) calls the parent class's same-named method.
        if method_node is not None and method_node.type == "super":
            return ast.Call(
                func=ast.Attribute(
                    value=ast.Call(
                        func=ast.Name(id="super", ctx=ast.Load()),
                        args=[],
                        keywords=[],
                    ),
                    attr=self._current_method_name,
                    ctx=ast.Load(),
                ),
                args=args,
                keywords=[],
            )

        # --- block_given? → _yield_block is not None ---
        if method == "block_given_is" and receiver is None:
            return ast.Compare(
                left=ast.Name(id="_yield_block", ctx=ast.Load()),
                ops=[ast.IsNot()],
                comparators=[ast.Constant(value=None)],
            )

        # No method field: space-before-bracket ambiguity.
        # `$data_items  [data_id]` is parsed as a call with method=$data_items
        # and no receiver, but should be a subscript. The argument [data_id]
        # is an array node — extract its elements as indices.
        if (
            receiver is None
            and method_node is not None
            and method_node.type
            in (
                "global_variable",
                "instance_variable",
                "class_variable",
            )
        ):
            recv_expr = self.resolve_expression(method_node)
            indices: list[ast.expr] = []
            if args_node:
                for child in args_node.children:
                    if child.is_named:
                        if child.type == "array":
                            for elem in child.children:
                                if elem.is_named:
                                    indices.append(self.resolve_expression(elem))
                        else:
                            indices.append(self.resolve_expression(child))
            if indices:
                idx_arg = (
                    indices[0]
                    if len(indices) == 1
                    else ast.Tuple(elts=indices, ctx=ast.Load())
                )
                return ast.Call(
                    func=ast.Name(id="_aget", ctx=ast.Load()),
                    args=[recv_expr, idx_arg],
                    keywords=[],
                )
            return recv_expr

        # No method, no receiver: bare call (shouldn't happen normally)
        if method_node is None:
            recv_expr = self.resolve_expression(receiver) if receiver else None
            if recv_expr is not None and args:
                idx_arg = (
                    args[0]
                    if len(args) == 1
                    else ast.Tuple(elts=args, ctx=ast.Load())
                )
                return ast.Call(
                    func=ast.Name(id="_aget", ctx=ast.Load()),
                    args=[recv_expr, idx_arg],
                    keywords=[],
                )
            return recv_expr or ast.Constant(value=None)

        if block_fn:
            args.append(ast.Name(id=block_fn, ctx=ast.Load()))
        elif (
            method == "new"
            and receiver
            and receiver.type == "constant"
            and self.sanitize_name(self.get_text(receiver)) == "Hash"
        ):
            # Hash.new {|h, k| h[k] = default} — default block for missing keys.
            blk = node.child_by_field_name("block")
            if blk:
                lam = self._block_to_lambda(blk)
                if lam is None:
                    # Multi-statement block: wrap in a lambda with exec
                    # (fallback — shouldn't happen for typical Hash.new blocks)
                    lam = ast.Lambda(
                        args=ast.arguments(
                            posonlyargs=[],
                            args=[ast.arg(arg="_h"), ast.arg(arg="_k")],
                            kwonlyargs=[],
                            kw_defaults=[],
                            defaults=[],
                        ),
                        body=ast.Constant(value=None),
                    )
                return ast.Call(
                    func=ast.Attribute(
                        value=ast.Name(id="Hash", ctx=ast.Load()),
                        attr="new",
                        ctx=ast.Load(),
                    ),
                    args=[],
                    keywords=[ast.keyword(arg="block", value=lam)],
                )
        else:
            # Inline block on any call used as a sub-expression
            # (e.g. Array.new(n) {|i| ...}, Fiber.new { ... },
            # arr.collect {|x| ...} + other): convert single-expr block to lambda.
            blk = node.child_by_field_name("block")
            if blk:
                lam = self._block_to_lambda(blk)
                if lam:
                    args.append(lam)

        if receiver:
            # At class body level, `self.new(args)` instantiates the class being
            # defined (e.g. `@@instance = self.new`), which isn't bound until
            # `_reopen_class` runs right after the class block.
            if (
                receiver.type == "self"
                and not in_method
                and self.current_class_name
                and method == "new"
            ):
                return ast.Call(
                    func=ast.Name(id="_DeferredSelfNew", ctx=ast.Load()),
                    args=args,
                    keywords=[],
                )
            # At class body level, `self.method(args)` for a method defined
            # in THIS body should be a bare call `method(args)` so
            # _classmethod.__call__ (which uses caller locals as cls) works.
            # Without this, _base_X.method() fails because _base_X is the
            # previous opening and doesn't have the new method yet.
            if (
                receiver.type == "self"
                and not in_method
                and self.current_class_name
                and self._current_body_constants
                and method in self._current_body_constants[-1]
            ):
                return ast.Call(
                    func=ast.Name(id=method, ctx=ast.Load()),
                    args=args,
                    keywords=[],
                )
            recv_expr: ast.expr | None = self.resolve_expression(receiver)
        else:
            # Route bare calls to self.method() in methods/blocks, but only
            # for identifier methods (not constants like Array, Hash, etc.)
            # and not for known global functions (load_data, print, etc.).
            # Use the unsanitized method_text for the global-func check:
            # _CALL_GLOBAL_FUNCS holds Ruby names ("raise", "lambda"), but
            # sanitize_name maps Python keywords to ``raise_``/``lambda_`` which
            # would miss the set and wrongly route to self.raise_/self.lambda_.
            if (
                in_method
                and method_node is not None
                and method_node.type == "identifier"
                and method_text not in _CALL_GLOBAL_FUNCS
            ):
                recv_expr = ast.Name(id="self", ctx=ast.Load())
            elif (
                in_method
                and method_node is not None
                and method_node.type == "constant"
                and method_text not in _CALL_GLOBAL_FUNCS
                and self.current_class_name
                and self._is_class_constant(self.current_class_name, method)
            ):
                # Uppercase alias/method (e.g. ``alias MINTO_init
                # initialize``) called bare — route to self.method() so it
                # resolves as a class attribute (bound method), not a global.
                recv_expr = ast.Name(id="self", ctx=ast.Load())
            else:
                recv_expr = None

        ctx = _CallCtx(
            method=method,
            receiver=receiver,
            args=args,
            recv_expr=recv_expr,
            block_fn=block_fn,
        )

        # --- Pre-is_lhs dispatch (special method routing) ---
        fn = _CALL_DISPATCH_PRE.get(method)
        if fn is not None:
            result = fn(ctx)
            if result is not None:
                return result
        else:
            mname = _CALL_METHOD_ROUTES.get(method)
            if mname is not None:
                result = getattr(self, mname)(ctx)
                if result is not None:
                    return result

        # --- Assignment target form ---
        # Must be checked BEFORE size/to_s routing so that
        # ``b.font.size = 24`` stays an attribute assignment, not ``len = 24``.
        if is_lhs:
            raw_method = self.get_text(method_node) if method_node else ""
            attr_name = (
                self.sanitize_name(raw_method[:-1])
                if raw_method.endswith("=")
                else method
            )
            if recv_expr:
                return ast.Attribute(
                    value=recv_expr, attr=attr_name, ctx=ast.Store()
                )
            else:
                return ast.Name(id=attr_name, ctx=ast.Store())

        # --- Post-is_lhs dispatch (numeric conversions) ---
        fn = _CALL_DISPATCH_POST.get(method)
        if fn is not None:
            result = fn(ctx)
            if result is not None:
                return result

        # If receiver is a range(...) call (e.g. (1..5).min, (1..5).include?(3)),
        # wrap it in Array(range(...)) so Array/Enumerable methods work on it.
        if (
            recv_expr is not None
            and isinstance(recv_expr, ast.Call)
            and isinstance(recv_expr.func, ast.Name)
            and recv_expr.func.id == "range"
        ):
            recv_expr = ast.Call(
                func=ast.Name(id="Array", ctx=ast.Load()),
                args=[recv_expr],
                keywords=[],
            )

        # --- General method call ---
        if not args:
            if recv_expr:
                func = ast.Attribute(value=recv_expr, attr=method, ctx=ast.Load())
                return ast.Call(func=func, args=[], keywords=[])
            else:
                return ast.Name(id=method, ctx=ast.Load())

        if recv_expr:
            func = ast.Attribute(value=recv_expr, attr=method, ctx=ast.Load())
        else:
            func = ast.Name(id=method, ctx=ast.Load())
        return ast.Call(func=func, args=args, keywords=[])

    # ==================================================================
    # Non-pure route handlers (need transpiler state — stay as methods)
    # ==================================================================

    def _route_method_defined(self, ctx: _CallCtx) -> ast.expr | None:
        # method_defined?
        if ctx.receiver is not None:
            return None
        # At class body level: check _base_ClassName for the method.
        if self.current_class_name and not any(
            c in ["method", "static-method"] for c in self._context_stack
        ):
            base_var = f"_base_{self.current_class_name}"
            return ast.Call(
                func=ast.Name(id="hasattr", ctx=ast.Load()),
                args=[ast.Name(id=base_var, ctx=ast.Load())] + ctx.args,
                keywords=[],
            )
        return ast.Constant(value=True)

    # ==================================================================
    # Non-call handlers
    # ==================================================================

    def _resolve_splat_argument(self, node: Node) -> ast.expr:
        # --- splat argument (*args) ---
        inner = None
        for child in node.children:
            if child.is_named:
                inner = child
                break
        if inner:
            return ast.Starred(value=self.resolve_expression(inner), ctx=ast.Load())
        return ast.Constant(value=None)

    def _resolve_block_argument(self, node: Node) -> ast.expr:
        # --- block argument (&block or &:symbol) ---
        inner = None
        for child in node.children:
            if child.is_named:
                inner = child
                break
        if inner is None:
            return ast.Constant(value=None)
        if inner.type in ("symbol", "simple_symbol", "bare_symbol"):
            sym = self.sanitize_name(self.get_text(inner).lstrip(":"))
            helper_map = {
                "to_i": "_to_i",
                "to_f": "_to_f",
                "to_s": "_to_s",
                "even_is": "_even",
                "odd_is": "_odd",
            }
            if sym in helper_map:
                body: ast.expr = ast.Call(
                    func=ast.Name(id=helper_map[sym], ctx=ast.Load()),
                    args=[ast.Name(id="_x", ctx=ast.Load())],
                    keywords=[],
                )
            else:
                body = ast.Call(
                    func=ast.Attribute(
                        value=ast.Name(id="_x", ctx=ast.Load()),
                        attr=sym,
                        ctx=ast.Load(),
                    ),
                    args=[],
                    keywords=[],
                )
            return ast.Lambda(
                args=ast.arguments(
                    posonlyargs=[],
                    args=[ast.arg(arg="_x")],
                    vararg=None,
                    kwonlyargs=[],
                    kw_defaults=[],
                    defaults=[],
                ),
                body=body,
            )
        expr = self.resolve_expression(inner)
        return ast.Starred(
            value=ast.IfExp(
                test=ast.Compare(
                    left=expr,
                    ops=[ast.IsNot()],
                    comparators=[ast.Constant(value=None)],
                ),
                body=ast.Tuple(elts=[expr], ctx=ast.Load()),
                orelse=ast.Tuple(elts=[], ctx=ast.Load()),
            ),
            ctx=ast.Load(),
        )

    def _resolve_lambda(self, node: Node) -> ast.expr:
        """Ruby 1.9 stabby lambda: ``-> { ... }`` or ``->(a, b = 0) { ... }``."""
        params_node = node.child_by_field_name("parameters")
        args: list[ast.arg] = []
        defaults: list[ast.expr] = []
        vararg: ast.arg | None = None
        param_names: set[str] = set()

        if params_node:
            for child in params_node.children:
                if child.type == "identifier":
                    pname = self.sanitize_name(self.get_text(child))
                    args.append(ast.arg(arg=pname))
                    param_names.add(pname)
                elif child.type == "optional_parameter":
                    name_n = child.child_by_field_name("name")
                    val_n = child.child_by_field_name("value")
                    if name_n is not None:
                        pname = self.sanitize_name(self.get_text(name_n))
                        args.append(ast.arg(arg=pname))
                        param_names.add(pname)
                        defaults.append(
                            self.resolve_expression(val_n)
                            if val_n is not None
                            else ast.Constant(value=None)
                        )
                elif child.type == "splat_parameter":
                    ident = next(
                        (c for c in child.children if c.type == "identifier"), None
                    )
                    vname = (
                        self.sanitize_name(self.get_text(ident))
                        if ident is not None
                        else "_splat_args"
                    )
                    vararg = ast.arg(arg=vname)
                    param_names.add(vname)
                elif child.type == "block_parameter":
                    ident = next(
                        (c for c in child.children if c.type == "identifier"), None
                    )
                    if ident is not None:
                        pname = self.sanitize_name(self.get_text(ident))
                        args.append(ast.arg(arg=pname))
                        defaults.append(ast.Constant(value=None))
                        param_names.add(pname)

        block_node = node.child_by_field_name("body")
        body_node = (
            block_node.child_by_field_name("body") if block_node is not None else None
        )
        children: list[Node] = []
        if body_node is not None:
            if body_node.type in ("block_body", "body_statement"):
                children = [
                    c
                    for c in body_node.children
                    if c.is_named and c.type != "comment"
                ]
            elif body_node.type != "comment":
                children = [body_node]

        in_class_body = not self._in_method and bool(self.current_class_name)
        ctx_kind = "method" if in_class_body else "block"
        self._context_stack.append(ctx_kind)
        if body_node is not None:
            self._collect_locals(body_node, param_names)
        self._local_scope.append(param_names)
        try:
            exprs: list[ast.expr] = []
            for ch in children:
                if ch.type == "assignment":
                    left = ch.child_by_field_name("left")
                    right = ch.child_by_field_name("right")
                    if left is not None and left.type == "element_reference":
                        nc = [c for c in left.children if c.is_named]
                        recv = self.resolve_expression(nc[0])
                        idx = (
                            self.resolve_expression(nc[1])
                            if len(nc) > 1
                            else ast.Constant(value=None)
                        )
                        val = self.resolve_expression(right)
                        exprs.append(
                            ast.Call(
                                func=ast.Name(id="_aset", ctx=ast.Load()),
                                args=[recv, idx, val],
                                keywords=[],
                            )
                        )
                    else:
                        exprs.append(self.resolve_expression(ch))
                else:
                    exprs.append(self.resolve_expression(ch))
        finally:
            self._context_stack.pop()
            self._local_scope.pop()

        if not exprs:
            body_expr: ast.expr = ast.Constant(value=None)
        elif len(exprs) == 1:
            body_expr = exprs[0]
        else:
            body_expr = ast.Subscript(
                value=ast.Tuple(elts=exprs, ctx=ast.Load()),
                slice=ast.Constant(value=-1),
                ctx=ast.Load(),
            )

        if in_class_body and self.current_class_name:
            body_expr = ast.Call(
                func=ast.Lambda(
                    args=ast.arguments(
                        posonlyargs=[],
                        args=[ast.arg(arg="self")],
                        vararg=None,
                        kwonlyargs=[],
                        kw_defaults=[],
                        defaults=[],
                    ),
                    body=body_expr,
                ),
                args=[ast.Name(id=self.current_class_name, ctx=ast.Load())],
                keywords=[],
            )

        if vararg is None and not args:
            vararg = ast.arg(arg="_block_extra")
        lam = ast.Lambda(
            args=ast.arguments(
                posonlyargs=[],
                args=args,
                vararg=vararg,
                kwonlyargs=[],
                kw_defaults=[],
                defaults=defaults,
            ),
            body=body_expr,
        )
        return ast.Call(
            func=ast.Name(id="proc", ctx=ast.Load()),
            args=[lam],
            keywords=[],
        )

    def _resolve_yield(self, node: Node) -> ast.expr:
        # --- yield ---
        # Ruby yield calls the block passed to the method. We generate a call
        # to _yield_block (a parameter added by visit_method when yield is used).
        self._uses_yield = True
        args: list[ast.expr] = []
        # yield args are in an argument_list child (not a field)
        for child in node.children:
            if child.type == "argument_list":
                for arg_child in child.children:
                    if arg_child.is_named:
                        args.append(self.resolve_expression(arg_child))
                break
        return ast.Call(
            func=ast.Name(id="_yield_block", ctx=ast.Load()),
            args=args,
            keywords=[],
        )

    def _resolve_next_expr(self, node: Node) -> ast.expr:
        # ``next`` in expression position (ternary branch, rescue modifier
        # body/default, etc.). As a statement it compiles to
        # ``raise NextFromBlock(value)``; as an expression it can't be a
        # ``raise``, so call ``_next_block(value)`` which raises for us.
        # ``_rescue`` re-raises NextFromBlock so it propagates correctly.
        args = self._block_control_args(node)
        return ast.Call(
            func=ast.Name(id="_next_block", ctx=ast.Load()),
            args=args,
            keywords=[],
        )

    def _resolve_break_expr(self, node: Node) -> ast.expr:
        # ``break`` in expression position — see ``_resolve_next_expr``.
        args = self._block_control_args(node)
        return ast.Call(
            func=ast.Name(id="_break_block", ctx=ast.Load()),
            args=args,
            keywords=[],
        )
