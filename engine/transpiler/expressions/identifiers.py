"""Identifier, variable, self, super, and scope-resolution handlers.

``_resolve_identifier_constant`` (the largest) handles bare identifiers and
constants: RGSS builtins, class-body constant resolution, in-method constant
lookup, and implicit-self method calls. Mixed into ``_ExpressionResolver``.
"""

from __future__ import annotations

import ast

from tree_sitter import Node

# Ruby Kernel/RGSS builtins that are never routed to ``self`` — called as bare
# globals. (Kept module-level so it isn't rebuilt on every resolve.)
_GLOBAL_FUNCS = {
    "load_data", "save_data", "msgbox", "msgbox_p",
    "rgss_main", "rgss_stop",
    "print", "puts", "p", "pp", "printf", "sprintf",
    "rand", "srand", "sleep", "exit", "raise", "fail",
    "require", "require_relative", "loop", "catch", "throw",
    "block_given?", "caller", "lambda", "proc",
    "abort", "at_exit", "binding", "freeze", "dup", "clone",
    "format", "gets", "select", "syscall", "system",
    "test", "trap", "warn", "Array", "Hash", "String",
    "Integer", "Float", "Rational", "Struct", "Enumerable", "Comparable",
    "eval",
}


class _IdentifierExpressions:
    """Mixin: identifier/variable/self ``_resolve_*`` handlers for ``SnakeOilTranspiler``."""

    def _resolve_instance_variable(self, node: Node) -> ast.expr:
        is_lhs = self._rx_lhs
        in_method = self._in_method
        # Route to ``self._var`` (underscore prefix) to avoid collision with
        # methods/properties of the same name. In Ruby, ``@var`` and ``def var``
        # are separate namespaces; in Python they share the attribute namespace.
        # The underscore prefix keeps them separate.
        name = "_" + self.sanitize_name(self.get_text(node).lstrip("@"))
        if in_method:
            return ast.Attribute(
                value=ast.Name(id="self", ctx=ast.Load()),
                attr=name,
                ctx=ast.Store() if is_lhs else ast.Load(),
            )
        if not is_lhs:
            default_expr: ast.expr = ast.Constant(value=None)
            if self.current_class_name:
                # Ruby class-instance variables (@ivar on a class) are NOT
                # inherited by subclasses: only read _base_Cls.__dict__ when
                # reopening the same class (_base_Cls.__name__ == Cls).
                base_id = f"_base_{self.current_class_name}"
                default_expr = ast.IfExp(
                    test=ast.Compare(
                        left=ast.Attribute(
                            value=ast.Name(id=base_id, ctx=ast.Load()),
                            attr="__name__",
                            ctx=ast.Load(),
                        ),
                        ops=[ast.Eq()],
                        comparators=[ast.Constant(value=self.current_class_name)],
                    ),
                    body=ast.Call(
                        func=ast.Attribute(
                            value=ast.Attribute(
                                value=ast.Name(id=base_id, ctx=ast.Load()),
                                attr="__dict__",
                                ctx=ast.Load(),
                            ),
                            attr="get",
                            ctx=ast.Load(),
                        ),
                        args=[ast.Constant(value=name), ast.Constant(value=None)],
                        keywords=[],
                    ),
                    orelse=ast.Constant(value=None),
                )
            return ast.Call(
                func=ast.Attribute(
                    value=ast.Call(
                        func=ast.Name(id="locals", ctx=ast.Load()),
                        args=[],
                        keywords=[],
                    ),
                    attr="get",
                    ctx=ast.Load(),
                ),
                args=[ast.Constant(value=name), default_expr],
                keywords=[],
            )
        return ast.Name(id=name, ctx=ast.Store())

    def _resolve_class_variable(self, node: Node) -> ast.expr:
        is_lhs = self._rx_lhs
        in_method = self._in_method
        name = self.sanitize_name(self.get_text(node))
        if in_method:
            return ast.Attribute(
                value=ast.Name(id="self", ctx=ast.Load()),
                attr=name,
                ctx=ast.Store() if is_lhs else ast.Load(),
            )
        return ast.Name(id=name, ctx=ast.Store() if is_lhs else ast.Load())

    def _resolve_global_variable(self, node: Node) -> ast.expr:
        is_lhs = self._rx_lhs
        name = self.get_text(node).lstrip("$")
        if name.isdigit():
            name = "group_" + name
        else:
            # Map Ruby special globals ($!, $@, $~, etc.) to valid Python identifiers
            special_globals = {
                "!": "_bang",
                "@": "_at",
                "~": "_tilde",
                "&": "_amp",
                "'": "_post",
                "`": "_pre",
                ";": "_sep",
                ",": "_ofs",
                "/": "_rs",
                "\\": "_ors",
                ".": "_lineno",
                "<": "_argf",
                ">": "_stdout",
                "0": "_prog",
                "*": "_argv",
                "?": "_status",
                "$": "_pid",
                ":": "_load_path",
                '"': "_loaded",
                "=": "_ofs",
            }
            name = special_globals.get(name, name)
        name = self.sanitize_name(name)
        return ast.Attribute(
            value=ast.Name(id="g", ctx=ast.Load()),
            attr=name,
            ctx=ast.Store() if is_lhs else ast.Load(),
        )

    def _resolve_identifier_constant(self, node: Node) -> ast.expr:
        is_lhs = self._rx_lhs
        in_method = self._in_method
        raw_name = self.get_text(node)
        name = self.sanitize_name(raw_name)
        # RGSS built-in classes are global names (initialized in main.py's
        # namespace). Routing to the global (not _RGSS.Bitmap) means scripts
        # that reopen a class (e.g., `class Bitmap; def set_filename; ...`)
        # get the reopened version with added methods.
        if name in [
            "Sprite",
            "Bitmap",
            "Graphics",
            "Input",
            "Viewport",
            "Window",
            "Plane",
            "Color",
            "Tone",
            "Rect",
            "Table",
        ]:
            return ast.Name(
                id=name,
                ctx=ast.Store() if is_lhs else ast.Load(),
            )

        # Class-body constant resolution: if inside a class body (not a method)
        # and the name is a known class constant from a PREVIOUS opening (not this body),
        # resolve via _base_ClassName.CONST so a reopen sees constants defined earlier.
        current_body = (
            self._current_body_constants[-1]
            if self._current_body_constants
            else set()
        )
        if (
            not in_method
            and not is_lhs
            and self.current_class_name
            and self._is_class_constant(self.current_class_name, name)
            and name not in current_body
        ):
            base_var = f"_base_{self.current_class_name}"
            return ast.Attribute(
                value=ast.Name(id=base_var, ctx=ast.Load()),
                attr=name,
                ctx=ast.Load(),
            )

        # Inside a method/block: Python class scope isn't visible to nested
        # functions, so class body constants NameError. Route known class
        # constants to self.CONST (works for classmethods where self=cls and
        # instance methods where self=instance -> class attr lookup).
        if in_method and not is_lhs and self.current_class_name:
            if self._is_class_constant(self.current_class_name, name):
                return ast.Attribute(
                    value=ast.Name(id="self", ctx=ast.Load()),
                    attr=name,
                    ctx=ast.Load(),
                )

        # Implicit self: bare method call inside a method (not in a block)
        # Only applies to identifiers (local vars / method calls), NOT constants.
        # Constants (uppercase initial) are always global namespace lookups.
        # In blocks, block params are tracked in _local_scope, so implicit
        # self still works for non-local method calls.
        #
        # Known global functions (Ruby Kernel/RGSS builtins) are never
        # routed to self — they're called as bare globals.
        if (
            node.type == "identifier"
            and not is_lhs
            and raw_name
            in (
                "rand",
                "srand",
                "exit",
                "abort",
                "caller",
                "gets",
                "rgss_stop",
                "module_function",
                "private",
                "private_class_method",
                "public_class_method",
                "protected",
                "public",
            )
            and not (
                self._local_scope
                and any(name in scope for scope in self._local_scope)
            )
        ):
            return ast.Call(
                func=ast.Name(id=name, ctx=ast.Load()), args=[], keywords=[]
            )

        if (
            node.type == "identifier"
            and in_method
            and not is_lhs
            and name not in ["self", "True", "False", "None", "g", "unknown"]
            and raw_name not in _GLOBAL_FUNCS
        ):
            # Local variable / parameter: plain name, not implicit self call
            if self._local_scope and any(
                name in scope for scope in self._local_scope
            ):
                return ast.Name(id=name, ctx=ast.Load())
            func = ast.Attribute(
                value=ast.Name(id="self", ctx=ast.Load()), attr=name, ctx=ast.Load()
            )
            return ast.Call(func=func, args=[], keywords=[])

        return ast.Name(id=name, ctx=ast.Store() if is_lhs else ast.Load())

    def _resolve_self(self, node: Node) -> ast.expr:
        in_method = self._in_method
        # At class/module body level (not inside a method), Ruby's `self` is the
        # class/module being defined. Python hasn't bound the class object yet
        # while executing its body, so route through `_self_ref(class_name)`
        # which resolves the reopened class or creates a live stub synced with
        # the in-progress body (then merged in place by `_reopen_class`).
        if not in_method and self.current_class_name:
            return ast.Call(
                func=ast.Name(id="_self_ref", ctx=ast.Load()),
                args=[ast.Constant(value=self.current_class_name)],
                keywords=[],
            )
        return ast.Name(id="self", ctx=ast.Load())

    def _resolve_super(self, node: Node) -> ast.expr:
        # Bare `super` (no parens) → super().<current_method>(*current_args)
        # Ruby's bare `super` forwards the current method's arguments (unlike
        # `super()` with empty parens, which calls with no args). Matches
        # visit_super in _statements.py.
        args: list[ast.expr] = [
            ast.Name(id=p, ctx=ast.Load())
            for p in self._current_method_params
        ]
        if self._current_method_vararg:
            args.append(
                ast.Starred(
                    value=ast.Name(id=self._current_method_vararg, ctx=ast.Load()),
                    ctx=ast.Load(),
                )
            )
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

    def _resolve_scope_resolution(self, node: Node) -> ast.expr:
        is_lhs = self._rx_lhs
        name = node.child_by_field_name("name")
        scope = node.child_by_field_name("scope")
        name_text = self.sanitize_name(self.get_text(name))
        # ::FS (no scope) means top-level constant — plain Name.
        if scope is None:
            return ast.Name(id=name_text, ctx=ast.Store() if is_lhs else ast.Load())
        scope_expr = self.resolve_expression(scope)
        return ast.Attribute(
            value=scope_expr,
            attr=name_text,
            ctx=ast.Store() if is_lhs else ast.Load(),
        )
