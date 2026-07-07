"""Statement visitors: ``visit_*`` methods that return ``ast.stmt`` nodes.

Mixed into ``SnakeOilTranspiler``. Each method handles one Ruby statement
construct (class/module/method defs, assignments, control flow, blocks,
return/break/next, alias, range). All operate on ``self`` and call
``self.resolve_expression`` / ``self.walk`` for sub-nodes."""

from __future__ import annotations

import ast

from tree_sitter import Node

from ._base import WalkResult


class _StatementVisitors:
    """Mixin: statement-level ``visit_*`` methods for ``SnakeOilTranspiler``."""

    def visit_identifier(self, node: Node) -> WalkResult:
        """Bare identifier used as a statement (e.g. a no-arg method call)."""
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_binary(self, node: Node) -> WalkResult:
        """A binary expression used as a statement (e.g. ``Foo::TABLE << {...}``)."""
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_constant(self, node: Node) -> WalkResult:
        """A bare constant used as a statement."""
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_element_reference(self, node: Node) -> WalkResult:
        """A subscript used as a statement (e.g. ``@cache[path]``).

        Without this, ``visit_default`` decomposes the node into its children,
        dropping the receiver and turning the index into a bare method call.
        """
        expr = self.resolve_expression(node)
        if isinstance(expr, ast.expr):
            return ast.Expr(value=expr)
        return expr

    def visit_self(self, node: Node) -> WalkResult:
        """``self`` used as a statement (e.g. implicit return value)."""
        return ast.Expr(value=ast.Name(id="self", ctx=ast.Load()))

    def visit_super(self, node: Node) -> WalkResult:
        """Ruby ``super`` (no parens) — forwards current method args to parent's same method."""
        args = [ast.Name(id=p, ctx=ast.Load()) for p in self._current_method_params]
        return ast.Expr(
            value=ast.Call(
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
        )

    def visit_instance_variable(self, node: Node) -> WalkResult:
        """``@var`` used as a statement (e.g. implicit return value)."""
        return ast.Expr(value=self.resolve_expression(node))

    def visit_heredoc_body(self, node: Node) -> None:
        """Consumed by the corresponding ``heredoc_beginning``; skip as a statement."""
        return None

    def visit_singleton_class(self, node: Node) -> WalkResult:
        """Handle ``class << self`` or ``class << SomeClass``.

        ``class << SomeClass`` → reopen SomeClass with classmethods.
        ``class << self`` → inline (methods become classmethods of current class).
        """
        self._context_stack.append("singleton_class")

        # Check if the object is a constant (class << BattleManager)
        obj_name: str | None = None
        for child in node.children:
            if child.type == "constant":
                obj_name = self.sanitize_name(self.get_text(child))
                break

        prev_class_name = self.current_class_name
        if obj_name:
            self.current_class_name = obj_name
            self._class_name_stack.append(obj_name)

        body_node = node.child_by_field_name("body")
        body: list[ast.stmt] = []
        if body_node:
            res = self.walk(body_node)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)

        self._context_stack.pop()
        if obj_name:
            self._class_name_stack.pop()
        self.current_class_name = prev_class_name

        if obj_name:
            # class << BattleManager -> reopen BattleManager with classmethods
            if not body:
                body = [ast.Pass()]
            base_var_name = f"_base_{obj_name}"
            assign_base = ast.Assign(
                targets=[ast.Name(id=base_var_name, ctx=ast.Store())],
                value=ast.Call(
                    func=ast.Attribute(
                        value=ast.Call(
                            func=ast.Name(id="globals", ctx=ast.Load()),
                            args=[],
                            keywords=[],
                        ),
                        attr="get",
                        ctx=ast.Load(),
                    ),
                    args=[
                        ast.Constant(value=obj_name),
                        ast.Name(id="object", ctx=ast.Load()),
                    ],
                    keywords=[],
                ),
            )
            class_def = ast.ClassDef(
                name=obj_name,
                bases=[ast.Name(id=base_var_name, ctx=ast.Load())],
                keywords=[],
                body=body,
                decorator_list=[],
            )
            reopen = ast.Assign(
                targets=[ast.Name(id=obj_name, ctx=ast.Store())],
                value=ast.Call(
                    func=ast.Name(id="_reopen_class", ctx=ast.Load()),
                    args=[
                        ast.Name(id=obj_name, ctx=ast.Load()),
                        ast.Name(id=base_var_name, ctx=ast.Load()),
                    ],
                    keywords=[],
                ),
            )
            return [assign_base, class_def, reopen]
        else:
            # class << self -> inline (methods become classmethods of current class)
            return body

    def visit_module(self, node: Node) -> WalkResult:
        """Handle ``module Name`` or scoped ``module A::B``.

        Produces the class-reopening pattern:
        ``_base_X = globals().get('X', object); class X(_base_X): ...``

        For scoped modules (``module A::B``), reopens A and defines B nested
        inside so ``A::B`` references (→ ``A.B``) work.
        """
        self._context_stack.append("module")
        name_node = node.child_by_field_name("name")

        # Scoped module def: `module A::B` -> reopen A, define B nested inside.
        if name_node is not None and name_node.type == "scope_resolution":
            scope_node = name_node.child_by_field_name("scope")
            inner_node = name_node.child_by_field_name("name")
            scope_name = self.sanitize_name(self.get_text(scope_node))
            inner_name = self.sanitize_name(self.get_text(inner_node))

            body_node = node.child_by_field_name("body")
            this_body = self._collect_class_constants(body_node, inner_name)
            prev_class_name = self.current_class_name
            self.current_class_name = inner_name
            self._class_name_stack.append(scope_name)
            self._class_name_stack.append(inner_name)
            self._current_body_constants.append(this_body)
            body: list[ast.stmt] = []
            if body_node:
                results = self.walk(body_node)
                if isinstance(results, list):
                    body.extend(r for r in results if isinstance(r, ast.stmt))
                elif isinstance(results, ast.stmt):
                    body.append(results)
            self._current_body_constants.pop()
            self._class_name_stack.pop()
            self._class_name_stack.pop()
            self.current_class_name = prev_class_name
            self._context_stack.pop()
            if not body:
                body = [ast.Pass()]

            # _base_A = globals().get('A', object); class A(_base_A):
            #     _base_B = getattr(_base_A, 'B', object); class B(_base_B): <body>
            scope_base = f"_base_{scope_name}"
            assign_scope_base = ast.Assign(
                targets=[ast.Name(id=scope_base, ctx=ast.Store())],
                value=ast.Call(
                    func=ast.Attribute(
                        value=ast.Call(
                            func=ast.Name(id="globals", ctx=ast.Load()),
                            args=[],
                            keywords=[],
                        ),
                        attr="get",
                        ctx=ast.Load(),
                    ),
                    args=[
                        ast.Constant(value=scope_name),
                        ast.Name(id="RubyObject", ctx=ast.Load()),
                    ],
                    keywords=[],
                ),
            )
            inner_base = f"_base_{inner_name}"
            assign_inner_base = ast.Assign(
                targets=[ast.Name(id=inner_base, ctx=ast.Store())],
                value=ast.Call(
                    func=ast.Name(id="getattr", ctx=ast.Load()),
                    args=[
                        ast.Name(id=scope_base, ctx=ast.Load()),
                        ast.Constant(value=inner_name),
                        ast.Name(id="RubyObject", ctx=ast.Load()),
                    ],
                    keywords=[],
                ),
            )
            inner_class = ast.ClassDef(
                name=inner_name,
                bases=[ast.Name(id=inner_base, ctx=ast.Load())],
                keywords=[],
                body=body,
                decorator_list=[],
            )
            scope_class = ast.ClassDef(
                name=scope_name,
                bases=[ast.Name(id=scope_base, ctx=ast.Load())],
                keywords=[],
                body=[assign_inner_base, inner_class],
                decorator_list=[],
            )
            return [assign_scope_base, scope_class]

        name = self.sanitize_name(self.get_text(name_node))
        body_node = node.child_by_field_name("body")
        this_body = self._collect_class_constants(body_node, name)
        prev_class_name = self.current_class_name
        self.current_class_name = name
        self._class_name_stack.append(name)
        self._current_body_constants.append(this_body)
        body = []
        if body_node:
            results = self.walk(body_node)
            if isinstance(results, list):
                body.extend(r for r in results if isinstance(r, ast.stmt))
            elif isinstance(results, ast.stmt):
                body.append(results)
        self._current_body_constants.pop()
        self._class_name_stack.pop()
        self.current_class_name = prev_class_name
        self._context_stack.pop()
        if not body:
            body = [ast.Pass()]

        # Reopening pattern: _base_X = globals().get('X', RubyObject); class X(_base_X):
        base_var_name = f"_base_{name}"
        assign_base = ast.Assign(
            targets=[ast.Name(id=base_var_name, ctx=ast.Store())],
            value=ast.Call(
                func=ast.Attribute(
                    value=ast.Call(
                        func=ast.Name(id="globals", ctx=ast.Load()),
                        args=[],
                        keywords=[],
                    ),
                    attr="get",
                    ctx=ast.Load(),
                ),
                args=[
                    ast.Constant(value=name),
                    ast.Name(id="RubyObject", ctx=ast.Load()),
                ],
                keywords=[],
            ),
        )
        class_def = ast.ClassDef(
            name=name,
            bases=[ast.Name(id=base_var_name, ctx=ast.Load())],
            keywords=[],
            body=body,
            decorator_list=[],
        )
        reopen_assign = ast.Assign(
            targets=[ast.Name(id=name, ctx=ast.Store())],
            value=ast.Call(
                func=ast.Name(id="_reopen_class", ctx=ast.Load()),
                args=[
                    ast.Name(id=name, ctx=ast.Load()),
                    ast.Name(id=base_var_name, ctx=ast.Load()),
                ],
                keywords=[],
            ),
        )
        return [assign_base, class_def, reopen_assign]

    def visit_class(self, node: Node) -> WalkResult:
        """Handle ``class Name < Superclass``.

        Produces the class-reopening pattern:
        ``_base_X = globals().get('X', Superclass); class X(_base_X): ...``

        RGSS base classes (Sprite, Bitmap, Window, etc.) are routed through
        ``_RGSS`` so they resolve to the engine implementations.
        """
        self._context_stack.append("class")
        name_node = node.child_by_field_name("name")
        name = self.sanitize_name(self.get_text(name_node))
        # Detect scoped class def (class A::B::C) for namespace registration.
        scoped_chain: list[str] | None = None
        if name_node is not None and name_node.type == "scope_resolution":
            scoped_chain = []
            cur = name_node
            while cur is not None and cur.type == "scope_resolution":
                inner = cur.child_by_field_name("name")
                scoped_chain.insert(0, self.sanitize_name(self.get_text(inner)))
                cur = cur.child_by_field_name("scope")
            if cur is not None:
                scoped_chain.insert(0, self.sanitize_name(self.get_text(cur)))

        prev_class_name = self.current_class_name
        self.current_class_name = name
        self._class_name_stack.append(name)

        superclass_node = node.child_by_field_name("superclass")
        bases: list[ast.expr] = []
        if superclass_node:
            sc_text = self.get_text(superclass_node).replace("<", "").strip()
            sc_name = self.sanitize_name(sc_text)
            if sc_text in [
                "Sprite",
                "Bitmap",
                "Window",
                "Scene_Base",
                "Viewport",
                "Plane",
                "Sprite_Base",
            ]:
                # Use globals().get('Name', _RGSS.Name) so a script-reopened
                # version (e.g. Scene_Base with update -> Graphics.update)
                # is preferred over the bare engine class.
                bases.append(
                    ast.Call(
                        func=ast.Attribute(
                            value=ast.Call(
                                func=ast.Name(id="globals", ctx=ast.Load()),
                                args=[],
                                keywords=[],
                            ),
                            attr="get",
                            ctx=ast.Load(),
                        ),
                        args=[
                            ast.Constant(value=sc_name),
                            ast.Attribute(
                                value=ast.Name(id="_RGSS", ctx=ast.Load()),
                                attr=sc_name,
                                ctx=ast.Load(),
                            ),
                        ],
                        keywords=[],
                    )
                )
            else:
                bases.append(ast.Name(id=sc_name, ctx=ast.Load()))

        # Class Reopening / Base Handling
        # Default base is RubyObject (returns nil for unset @var). When
        # reopening, globals().get('X', RubyObject) picks up the prior def.
        base_expr = bases[0] if bases else ast.Name(id="RubyObject", ctx=ast.Load())
        base_var_name = f"_base_{name}"

        assign_base = ast.Assign(
            targets=[ast.Name(id=base_var_name, ctx=ast.Store())],
            value=ast.Call(
                func=ast.Attribute(
                    value=ast.Call(
                        func=ast.Name(id="globals", ctx=ast.Load()),
                        args=[],
                        keywords=[],
                    ),
                    attr="get",
                    ctx=ast.Load(),
                ),
                args=[ast.Constant(value=name), base_expr],
                keywords=[],
            ),
        )

        body_node = node.child_by_field_name("body")
        this_body = self._collect_class_constants(body_node, name)
        self._current_body_constants.append(this_body)
        body: list[ast.stmt] = []
        if body_node:
            results = self.walk(body_node)
            if isinstance(results, list):
                body.extend(r for r in results if isinstance(r, ast.stmt))
            elif isinstance(results, ast.stmt):
                body.append(results)
        self._current_body_constants.pop()
        self._class_name_stack.pop()

        self._context_stack.pop()
        self.current_class_name = prev_class_name

        if not body:
            body = [ast.Pass()]

        class_def = ast.ClassDef(
            name=name,
            bases=[ast.Name(id=base_var_name, ctx=ast.Load())],
            keywords=[],
            body=body,
            decorator_list=[],
        )
        # After creating the class, if this was a reopen (the class already
        # existed), copy new methods to the original class and restore it.
        # This matches Ruby's in-place class modification semantics.
        reopen_assign = ast.Assign(
            targets=[ast.Name(id=name, ctx=ast.Store())],
            value=ast.Call(
                func=ast.Name(id="_reopen_class", ctx=ast.Load()),
                args=[
                    ast.Name(id=name, ctx=ast.Load()),
                    ast.Name(id=base_var_name, ctx=ast.Load()),
                ],
                keywords=[],
            ),
        )
        # For scoped classes (class A::B::C), register the flat-name class
        # into its nested namespace so A.B.C references resolve at runtime.
        if scoped_chain is not None and len(scoped_chain) >= 2:
            register_call = ast.Expr(
                value=ast.Call(
                    func=ast.Name(id="_register_scoped", ctx=ast.Load()),
                    args=[
                        ast.List(
                            elts=[ast.Constant(value=c) for c in scoped_chain],
                            ctx=ast.Load(),
                        ),
                        ast.Name(id=name, ctx=ast.Load()),
                    ],
                    keywords=[],
                )
            )
            return [assign_base, class_def, reopen_assign, register_call]
        return [assign_base, class_def, reopen_assign]

    def visit_method(self, node: Node) -> ast.FunctionDef:
        """Handle ``def name(params) body end`` and ``def self.name(params) body end``.

        - ``initialize`` → ``__init__``
        - Singleton methods (``def self.x``) get the ``_classmethod`` decorator
        - Self-referencing default values are deferred into the body (Ruby
          evaluates defaults at call time)
        - The last expression becomes an implicit return (Ruby idiom)
        - Local variables are pre-scanned to distinguish locals from implicit
          self method calls
        """
        name_text = self.get_text(node.child_by_field_name("name"))
        name = self.sanitize_name(name_text)
        if name == "initialize":
            name = "__init__"

        is_static = False
        if node.type == "singleton_method" or "singleton_class" in self._context_stack:
            is_static = True

        self._context_stack.append("static-method" if is_static else "method")

        args: list[ast.arg] = [ast.arg(arg="self")]

        defaults: list[ast.expr] = []
        deferred_defaults: list[tuple[str, ast.expr]] = []
        vararg: ast.arg | None = None
        params_node = node.child_by_field_name("parameters")
        if params_node:
            for child in params_node.children:
                if child.type == "identifier":
                    args.append(ast.arg(arg=self.sanitize_name(self.get_text(child))))
                elif child.type == "optional_parameter":
                    p_name = self.sanitize_name(self.get_text(child.children[0]))
                    p_val = self.resolve_expression(child.children[2])
                    args.append(ast.arg(arg=p_name))
                    if self._contains_self(p_val):
                        # Ruby evaluates defaults at call time; defer self-referencing defaults
                        defaults.append(ast.Constant(value=None))
                        deferred_defaults.append((p_name, p_val))
                    else:
                        defaults.append(p_val)
                elif child.type == "splat_parameter":
                    # *args — extract the identifier name (may be unnamed bare *)
                    id_node = child.child_by_field_name("name")
                    if id_node is None:
                        for c in child.children:
                            if c.type == "identifier":
                                id_node = c
                                break
                    if id_node is not None:
                        vname = self.sanitize_name(self.get_text(id_node))
                        vararg = ast.arg(arg=vname)
                elif child.type == "block_parameter":
                    # &block — treat as a regular parameter (Python has no &block)
                    id_node = child.child_by_field_name("name")
                    if id_node is None:
                        for c in child.children:
                            if c.type == "identifier":
                                id_node = c
                                break
                    if id_node is not None:
                        bname = self.sanitize_name(self.get_text(id_node))
                        args.append(ast.arg(arg=bname))

        body_node = node.child_by_field_name("body")
        body: list[ast.stmt] = []
        # Build local scope: parameters + locally-assigned variables, so bare
        # identifiers resolve to locals instead of implicit self.method() calls.
        local_scope: set[str] = set()
        for arg in args[1:]:
            local_scope.add(arg.arg)
        if vararg is not None:
            local_scope.add(vararg.arg)
        if body_node:
            self._collect_locals(body_node, local_scope)
        self._local_scope.append(local_scope)
        self._current_method_params = [arg.arg for arg in args[1:]]
        self._current_method_name = name
        self._uses_yield = False
        if body_node:
            results = self.walk(body_node)
            if isinstance(results, list):
                for r in results:
                    if isinstance(r, ast.stmt):
                        body.append(r)
                    elif isinstance(r, ast.expr):
                        # __init__ can't return a value in Python
                        if name == "__init__":
                            body.append(ast.Expr(value=r))
                        else:
                            body.append(ast.Return(value=r))
            elif isinstance(results, ast.stmt):
                body.append(results)
            elif isinstance(results, ast.expr):
                if name == "__init__":
                    body.append(ast.Expr(value=results))
                else:
                    body.append(ast.Return(value=results))
        self._local_scope.pop()

        # Inject deferred default-value assignments at the start of the body
        if deferred_defaults:
            prelude: list[ast.stmt] = []
            for p_name, p_val in deferred_defaults:
                prelude.append(
                    ast.If(
                        test=ast.Compare(
                            left=ast.Name(id=p_name, ctx=ast.Load()),
                            ops=[ast.Is()],
                            comparators=[ast.Constant(value=None)],
                        ),
                        body=[
                            ast.Assign(
                                targets=[ast.Name(id=p_name, ctx=ast.Store())],
                                value=p_val,
                            )
                        ],
                        orelse=[],
                    )
                )
            body = prelude + body

        # If the method uses yield, add _yield_block=None parameter
        if self._uses_yield:
            args.append(ast.arg(arg="_yield_block"))
            defaults.append(ast.Constant(value=None))
            local_scope.add("_yield_block")

        if not body:
            body = [ast.Pass()]
        elif body and name != "__init__" and not any(
            isinstance(stmt, (ast.Return, ast.Pass, ast.Raise)) for stmt in body
        ):
            # Ruby implicit return: last expression becomes a return statement.
            # Recurses into if/elif/else branches so the last expression in each
            # branch is returned. Skipped for __init__ (Python forbids returning).
            self._implicit_return(body)

        decorator_list: list[ast.expr] = []
        if is_static:
            decorator_list.append(ast.Name(id="_classmethod", ctx=ast.Load()))

        res = ast.FunctionDef(
            name=name,
            args=ast.arguments(
                posonlyargs=[],
                args=args,
                vararg=vararg,
                kwonlyargs=[],
                kw_defaults=[],
                defaults=defaults,
            ),
            body=body,
            decorator_list=decorator_list,
        )
        self._context_stack.pop()
        return res

    def visit_singleton_method(self, node: Node) -> ast.FunctionDef:
        """``def self.name`` — delegates to visit_method (which checks node.type)."""
        return self.visit_method(node)

    def visit_scope_resolution(self, node: Node) -> ast.Expr:
        """``A::B`` as a statement — wrap the resolved expression in ast.Expr."""
        return ast.Expr(value=self.resolve_expression(node))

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
        value = self.resolve_expression(right)
        # Unwrap splat: `x, y, z = *arr` → `x, y, z = arr` (Python auto-unpacks)
        if isinstance(value, ast.Starred):
            value = value.value
        # Subscript assignment (arr[i] = v): use _aset to auto-extend lists
        if isinstance(target, ast.Subscript):
            return ast.Expr(
                value=ast.Call(
                    func=ast.Name(id="_aset", ctx=ast.Load()),
                    args=[target.value, target.slice, value],
                    keywords=[],
                )
            )
        return ast.Assign(targets=[target], value=value)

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
        if op_text == "||=":
            read = self.resolve_expression(left, is_lhs=False)
            try_body = [
                ast.Assign(
                    targets=[target],
                    value=ast.BoolOp(op=ast.Or(), values=[read, value]),
                )
            ]
            except_body = [ast.Assign(targets=[target], value=value)]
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
                ast.Assign(
                    targets=[target],
                    value=ast.BoolOp(op=ast.And(), values=[read, value]),
                )
            ]
            except_body = [ast.Assign(targets=[target], value=ast.Constant(value=None))]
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

        op_map: dict[str, type[ast.AST]] = {
            "+=": ast.Add,
            "-=": ast.Sub,
            "*=": ast.Mult,
            "/=": ast.Div,
            "%=": ast.Mod,
            "**=": ast.Pow,
            "|=": ast.BitOr,
            "&=": ast.BitAnd,
            "^=": ast.BitXor,
            "<<=": ast.LShift,
            ">>=": ast.RShift,
        }
        op_class = op_map.get(op_text, ast.Add)
        return ast.AugAssign(target=target, op=op_class(), value=value)

    def visit_call(self, node: Node) -> WalkResult:
        """Handle a method call with a block (``foo do |x| ... end``).

        The block is extracted into a nested function ``_block_N`` and passed
        as the last argument to the call. Block bodies use 'block' context
        (no implicit self).

        Special case: ``instance_eval``/``class_eval``/``module_eval`` with a
        block inlines the block body directly into the current scope (class
        body or top level), since these eval the block in the receiver's
        context — for crash-free execution, that means the current scope.
        """
        block = node.child_by_field_name("block")
        if not block:
            return ast.Expr(value=self.resolve_expression(node))

        # Check for instance_eval/class_eval/module_eval with a block —
        # inline the block body instead of wrapping in a function.
        method_node = node.child_by_field_name("method")
        method_name = (
            self.sanitize_name(self.get_text(method_node))
            if method_node
            else ""
        )
        if method_name in ("instance_eval", "class_eval", "module_eval"):
            body_node = block.child_by_field_name("body")
            stmts: list[ast.stmt] = []
            if body_node:
                res = self.walk(body_node)
                if isinstance(res, list):
                    stmts.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    stmts.append(res)
            if not stmts:
                stmts = [ast.Pass()]
            return stmts

        # Save context - block bodies should NOT use implicit self
        self._context_stack.append("block")
        self._block_counter += 1
        fn_name = f"_block_{self._block_counter}"

        args: list[ast.arg] = []
        params_node = block.child_by_field_name("parameters")
        block_params: set[str] = set()
        if params_node:
            for child in params_node.children:
                if child.type == "identifier":
                    pname = self.sanitize_name(self.get_text(child))
                    args.append(ast.arg(arg=pname))
                    block_params.add(pname)
        # Track block params + body locals in _local_scope so implicit-self
        # routing knows they're locals, not method calls.
        self._collect_locals(block.child_by_field_name("body"), block_params)
        self._local_scope.append(block_params)

        # Capture class body constants as default args so the block (a nested
        # function) can access them. Python class scope isn't visible to nested
        # functions, so we close over them explicitly.
        # Use locals().get() so names not yet defined (methods defined later)
        # don't crash — they'll be None and resolved via _base_ClassName at call.
        defaults: list[ast.expr] = []
        in_method_ctx = any(
            c in ["method", "static-method"] for c in self._context_stack
        )
        if (
            not in_method_ctx
            and self.current_class_name
            and self._current_body_constants
        ):
            for cname in self._current_body_constants[-1]:
                args.append(ast.arg(arg=cname))
                defaults.append(
                    ast.Call(
                        func=ast.Attribute(
                            value=ast.Call(
                                func=ast.Name(id="locals", ctx=ast.Load()),
                                args=[],
                                keywords=[],
                            ),
                            attr="get",
                            ctx=ast.Load(),
                        ),
                        args=[ast.Constant(value=cname)],
                        keywords=[],
                    )
                )

        body_node = block.child_by_field_name("body")
        body: list[ast.stmt] = []
        if body_node:
            res = self.walk(body_node)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)

        if not body:
            body = [ast.Pass()]
        elif not any(
            isinstance(stmt, (ast.Return, ast.Pass, ast.Raise)) for stmt in body
        ):
            # Ruby implicit return: last expression in block becomes return.
            self._implicit_return(body)

        self._context_stack.pop()  # Pop 'block'
        self._local_scope.pop()  # Pop block params

        fn_def = ast.FunctionDef(
            name=fn_name,
            args=ast.arguments(
                posonlyargs=[],
                args=args,
                kwonlyargs=[],
                kw_defaults=[],
                defaults=defaults,
            ),
            body=body,
            decorator_list=[],
        )

        expr = self.resolve_expression(node, block_fn=fn_name)
        return [fn_def, ast.Expr(value=expr)]

    def visit_case(self, node: Node) -> ast.stmt:
        """``case expr when pat ... else ... end`` → ``if/elif/else`` chain.

        Ruby ``case`` uses ``===`` for matching:
        - Range pattern (``0..5``) → ``value in range(...)``
        - Class constant (``String``) → ``isinstance(value, String)``
        - Other → ``value == pattern``
        Multiple patterns in one ``when`` (``when 1, 2``) are OR'd.
        ``case`` without a value treats each ``when`` pattern as a standalone condition.
        """
        case_value_node: Node | None = None
        when_nodes: list[Node] = []
        else_node: Node | None = None
        for child in node.children:
            if child.type == "when":
                when_nodes.append(child)
            elif child.type == "else":
                else_node = child
            elif (
                child.is_named
                and case_value_node is None
                and child.type not in ("comment",)
            ):
                case_value_node = child

        case_expr: ast.expr | None = None
        if case_value_node:
            case_expr = self.resolve_expression(case_value_node)

        # Build else body (innermost orelse)
        orelse: list[ast.stmt] = []
        if else_node:
            for child in else_node.children:
                if child.is_named:
                    res = self.walk(child)
                    if isinstance(res, list):
                        orelse.extend(r for r in res if isinstance(r, ast.stmt))
                    elif isinstance(res, ast.stmt):
                        orelse.append(res)
            if not orelse:
                orelse = [ast.Pass()]

        # Build if/elif chain from last when to first
        for when_node in reversed(when_nodes):
            patterns: list[Node] = []
            then_node: Node | None = None
            for child in when_node.children:
                if child.type == "pattern":
                    patterns.append(child)
                elif child.type == "then":
                    then_node = child

            # Build condition: case_value === pat1 or case_value === pat2 ...
            conditions: list[ast.expr] = []
            for pattern in patterns:
                inner = pattern.children[0] if pattern.children else pattern
                pattern_expr = self.resolve_expression(inner)
                if case_expr is not None:
                    if inner.type == "range":
                        # Range: value in range(...)
                        conditions.append(
                            ast.Compare(
                                left=case_expr,
                                ops=[ast.In()],
                                comparators=[pattern_expr],
                            )
                        )
                    elif inner.type == "constant":
                        # Class: isinstance(value, Class)
                        conditions.append(
                            ast.Call(
                                func=ast.Name(id="isinstance", ctx=ast.Load()),
                                args=[case_expr, pattern_expr],
                                keywords=[],
                            )
                        )
                    else:
                        conditions.append(
                            ast.Compare(
                                left=case_expr,
                                ops=[ast.Eq()],
                                comparators=[pattern_expr],
                            )
                        )
                else:
                    # case without value: pattern is a standalone condition
                    conditions.append(pattern_expr)

            if len(conditions) == 1:
                test = conditions[0]
            elif len(conditions) > 1:
                test = ast.BoolOp(op=ast.Or(), values=conditions)
            else:
                test = ast.Constant(value=True)

            # Build body from then node
            body: list[ast.stmt] = []
            if then_node:
                for child in then_node.children:
                    if child.is_named:
                        res = self.walk(child)
                        if isinstance(res, list):
                            body.extend(r for r in res if isinstance(r, ast.stmt))
                        elif isinstance(res, ast.stmt):
                            body.append(res)
            if not body:
                body = [ast.Pass()]

            orelse = [ast.If(test=test, body=body, orelse=orelse)]

        if orelse:
            return orelse[0]
        return ast.Pass()

    def visit_if(self, node: Node) -> ast.If:
        """``if cond ... elsif ... else ... end`` → ``ast.If`` (elif via nested orelse)."""
        condition = node.child_by_field_name("condition")
        consequence = node.child_by_field_name("consequence")
        alternative = node.child_by_field_name("alternative")
        test = self._make_condition(condition)
        body: list[ast.stmt] = []
        if consequence:
            res = self.walk(consequence)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        orelse: list[ast.stmt] = []
        if alternative:
            if alternative.type == "elsif":
                # Elsif becomes a nested if in the orelse
                orelse.append(self._visit_elsif(alternative))
            else:
                res = self.walk(alternative)
                if isinstance(res, list):
                    orelse.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    orelse.append(res)
        return ast.If(test=test, body=body, orelse=orelse)

    def _visit_elsif(self, node: Node) -> ast.If:
        """Handle an ``elsif`` node → nested ``ast.If``.

        An elsif has a condition, a ``then`` body, and optionally another
        ``elsif`` or an ``else`` as further alternatives.
        """
        condition: Node | None = None
        consequence: Node | None = None
        alternative: Node | None = None
        for i, child in enumerate(node.children):
            fn = node.field_name_for_child(i)
            if fn == "condition":
                condition = child
            elif child.type == "then":
                consequence = child
            elif child.type == "elsif":
                alternative = child
            elif child.type == "else":
                alternative = child
        test = self._make_condition(condition)
        body: list[ast.stmt] = []
        if consequence:
            res = self.walk(consequence)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        orelse: list[ast.stmt] = []
        if alternative:
            if alternative.type == "elsif":
                orelse.append(self._visit_elsif(alternative))
            else:
                res = self.walk(alternative)
                if isinstance(res, list):
                    orelse.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    orelse.append(res)
        return ast.If(test=test, body=body, orelse=orelse)

    def visit_unless(self, node: Node) -> ast.If:
        """``unless cond ... end`` → ``if not cond ...``."""
        condition = node.child_by_field_name("condition")
        consequence = node.child_by_field_name("consequence")
        test = ast.UnaryOp(op=ast.Not(), operand=self._make_condition(condition))
        body: list[ast.stmt] = []
        if consequence:
            res = self.walk(consequence)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        return ast.If(test=test, body=body, orelse=[])

    def visit_begin(self, node: Node) -> ast.Try:
        """``begin ... rescue ... ensure ... end`` → ``try/except/finally``.

        Ruby ``begin`` blocks with ``rescue`` become Python ``try``. Multiple
        ``rescue`` clauses become multiple ``except``. A bare ``rescue`` (no
        exception class) catches ``Exception``. ``ensure`` becomes ``finally``.
        A ``begin`` with no ``rescue``/``ensure`` is just a block scope —
        return its body statements directly.
        """
        body: list[ast.stmt] = []
        handlers: list[ast.ExceptHandler] = []
        finalbody: list[ast.stmt] = []

        for child in node.children:
            if not child.is_named:
                continue
            if child.type == "rescue":
                # Parse rescue clause: optional exception class(es), optional
                # ``=> var``, then the body (in "then" child).
                exc_types: list[ast.expr] = []
                exc_var: str | None = None
                rescue_body: list[ast.stmt] = []
                for rchild in child.children:
                    if not rchild.is_named:
                        continue
                    if rchild.type == "exceptions":
                        # One or more exception class names
                        for exc in rchild.children:
                            if exc.is_named:
                                exc_types.append(self.resolve_expression(exc))
                    elif rchild.type == "exception_variable":
                        # ``=> e`` — the variable name
                        for ev in rchild.children:
                            if ev.is_named and ev.type == "identifier":
                                exc_var = self.get_text(ev)
                    elif rchild.type == "then":
                        res = self.walk(rchild)
                        if isinstance(res, list):
                            rescue_body.extend(
                                r for r in res if isinstance(r, ast.stmt)
                            )
                        elif isinstance(res, ast.stmt):
                            rescue_body.append(res)
                # Build the except handler type
                if exc_types:
                    if len(exc_types) == 1:
                        exc_type: ast.expr | None = exc_types[0]
                    else:
                        exc_type = ast.Tuple(elts=exc_types, ctx=ast.Load())
                else:
                    exc_type = ast.Name(id="Exception", ctx=ast.Load())
                if not rescue_body:
                    rescue_body = [ast.Pass()]
                handlers.append(
                    ast.ExceptHandler(
                        type=exc_type,
                        name=exc_var,
                        body=rescue_body,
                    )
                )
            elif child.type == "ensure":
                for echild in child.children:
                    if echild.is_named and echild.type == "then":
                        res = self.walk(echild)
                        if isinstance(res, list):
                            finalbody.extend(
                                r for r in res if isinstance(r, ast.stmt)
                            )
                        elif isinstance(res, ast.stmt):
                            finalbody.append(res)
            elif child.type in ("begin", "then"):
                # The body of the begin block (before rescue/ensure)
                res = self.walk(child)
                if isinstance(res, list):
                    body.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    body.append(res)
            elif child.type == "else":
                # ``else`` clause in begin (runs if no exception)
                # Append as part of try body — rare in RGSS scripts
                res = self.walk(child)
                if isinstance(res, list):
                    body.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    body.append(res)
            else:
                # Body statements that are direct children of begin
                # (not inside a "then" node)
                res = self.walk(child)
                if isinstance(res, list):
                    body.extend(r for r in res if isinstance(r, ast.stmt))
                elif isinstance(res, ast.stmt):
                    body.append(res)

        if not handlers and not finalbody:
            # Plain begin block — just return the body statements
            return body if body else [ast.Pass()]

        if not body:
            body = [ast.Pass()]
        return ast.Try(
            body=body,
            handlers=handlers,
            orelse=[],
            finalbody=finalbody,
        )

    def visit_if_modifier(self, node: Node) -> ast.If:
        """``expr if cond`` → ``if cond: expr``."""
        body_node: Node | None = None
        cond_node: Node | None = None
        found_if = False
        for child in node.children:
            if child.type == "if" or self.get_text(child) == "if":
                found_if = True
                continue
            if not found_if and child.is_named:
                body_node = child
            elif found_if and child.is_named:
                cond_node = child
                break

        test = self._make_condition(cond_node)
        body_stmt: WalkResult = self.walk(body_node)
        body: list[ast.stmt] = []
        if isinstance(body_stmt, ast.stmt):
            body = [body_stmt]
        elif isinstance(body_stmt, ast.expr):
            body = [ast.Expr(value=body_stmt)]
        elif isinstance(body_stmt, list):
            for item in body_stmt:
                if isinstance(item, ast.stmt):
                    body.append(item)
                elif isinstance(item, ast.expr):
                    body.append(ast.Expr(value=item))
        if not body:
            body = [ast.Pass()]
        return ast.If(test=test, body=body, orelse=[])

    def visit_unless_modifier(self, node: Node) -> ast.If:
        """``expr unless cond`` → ``if not cond: expr``."""
        body_node: Node | None = None
        cond_node: Node | None = None
        found_unless = False
        for child in node.children:
            if child.type == "unless" or self.get_text(child) == "unless":
                found_unless = True
                continue
            if not found_unless and child.is_named:
                body_node = child
            elif found_unless and child.is_named:
                cond_node = child
                break

        test = ast.UnaryOp(op=ast.Not(), operand=self._make_condition(cond_node))
        body_stmt: WalkResult = self.walk(body_node)
        body: list[ast.stmt] = []
        if isinstance(body_stmt, ast.stmt):
            body = [body_stmt]
        elif isinstance(body_stmt, ast.expr):
            body = [ast.Expr(value=body_stmt)]
        elif isinstance(body_stmt, list):
            for item in body_stmt:
                if isinstance(item, ast.stmt):
                    body.append(item)
                elif isinstance(item, ast.expr):
                    body.append(ast.Expr(value=item))
        if not body:
            body = [ast.Pass()]
        return ast.If(test=test, body=body, orelse=[])

    def visit_while_modifier(self, node: Node) -> ast.While:
        """``expr while cond`` → ``while cond: expr``.

        Ruby's modifier form evaluates the condition first, then the body if true,
        repeating. Maps directly to a Python ``while`` loop.
        """
        body_node: Node | None = None
        cond_node: Node | None = None
        found_while = False
        for child in node.children:
            if child.type == "while" or self.get_text(child) == "while":
                found_while = True
                continue
            if not found_while and child.is_named:
                body_node = child
            elif found_while and child.is_named:
                cond_node = child
                break

        test = self._make_condition(cond_node)
        body_stmt: ast.stmt | None = self.walk(body_node)  # type: ignore[assignment]
        if isinstance(body_stmt, ast.expr):
            body_stmt = ast.Expr(value=body_stmt)
        elif isinstance(body_stmt, list) and len(body_stmt) == 1:
            body_stmt = body_stmt[0]

        if not isinstance(body_stmt, ast.stmt):
            body_stmt = ast.Pass()
        return ast.While(test=test, body=[body_stmt], orelse=[])

    def visit_until_modifier(self, node: Node) -> ast.While:
        """``expr until cond`` → ``while not cond: expr``."""
        body_node: Node | None = None
        cond_node: Node | None = None
        found_until = False
        for child in node.children:
            if child.type == "until" or self.get_text(child) == "until":
                found_until = True
                continue
            if not found_until and child.is_named:
                body_node = child
            elif found_until and child.is_named:
                cond_node = child
                break

        test = ast.UnaryOp(op=ast.Not(), operand=self._make_condition(cond_node))
        body_stmt: ast.stmt | None = self.walk(body_node)  # type: ignore[assignment]
        if isinstance(body_stmt, ast.expr):
            body_stmt = ast.Expr(value=body_stmt)
        elif isinstance(body_stmt, list) and len(body_stmt) == 1:
            body_stmt = body_stmt[0]

        if not isinstance(body_stmt, ast.stmt):
            body_stmt = ast.Pass()
        return ast.While(test=test, body=[body_stmt], orelse=[])

    def visit_while(self, node: Node) -> ast.While:
        """``while cond ... end`` → ``ast.While``."""
        condition = node.child_by_field_name("condition")
        body_node = node.child_by_field_name("body")
        test = self._make_condition(condition)
        body: list[ast.stmt] = []
        if body_node:
            res = self.walk(body_node)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        return ast.While(test=test, body=body, orelse=[])

    def visit_until(self, node: Node) -> ast.While:
        """``until cond ... end`` → ``while not cond ...``."""
        condition = node.child_by_field_name("condition")
        body_node = node.child_by_field_name("body")
        test = ast.UnaryOp(op=ast.Not(), operand=self._make_condition(condition))
        body: list[ast.stmt] = []
        if body_node:
            res = self.walk(body_node)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        return ast.While(test=test, body=body, orelse=[])

    def visit_for(self, node: Node) -> ast.For:
        """``for var in iterable do ... end`` → ``ast.For``."""
        var_node: Node | None = None
        iter_node: Node | None = None
        body_node: Node | None = None
        for child in node.children:
            if child.type == "identifier" and var_node is None:
                var_node = child
            elif child.type == "in":
                for c in child.children:
                    if c.is_named:
                        iter_node = c
                        break
            elif child.type == "do":
                body_node = child
        target = ast.Name(
            id=self.sanitize_name(self.get_text(var_node)), ctx=ast.Store()
        )
        iter_expr = self.resolve_expression(iter_node)
        body: list[ast.stmt] = []
        if body_node:
            res = self.walk(body_node)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)
        if not body:
            body = [ast.Pass()]
        return ast.For(target=target, iter=iter_expr, body=body, orelse=[])

    def visit_return(self, node: Node) -> ast.stmt:
        """``return expr`` → ``ast.Return``.

        Special case: ``return x op= y`` → ``x op= y; return x`` (the assignment
        must execute before the return reads x).
        """
        value: ast.expr | None = None
        arg = node.child_by_field_name("argument")
        if arg is None:
            for child in node.children:
                if child.type == "argument_list":
                    arg = child
                    break
        if arg:
            if arg.type == "argument_list":
                exprs = [c for c in arg.children if c.is_named]
                if len(exprs) == 1 and exprs[0].type == "operator_assignment":
                    # return x op= y  ->  x op= y; return x
                    opassign = exprs[0]
                    assign_stmt = self.visit_operator_assignment(opassign)
                    left = opassign.child_by_field_name("left")
                    read_val = self.resolve_expression(left, is_lhs=False)
                    return [assign_stmt, ast.Return(value=read_val)]
                resolved = [self.resolve_expression(c) for c in exprs]
                if len(resolved) == 1:
                    value = resolved[0]
                elif len(resolved) > 1:
                    value = ast.Tuple(elts=resolved, ctx=ast.Load())
            else:
                value = self.resolve_expression(arg)
        return ast.Return(value=value)

    def _unwrap_return_expr(self, node: Node | None) -> ast.expr:
        """Resolve a node, unwrapping ``return`` into just its value expression.

        Ruby ``return expr`` is an expression (returns expr's value). Python
        ``return`` is a statement and can't appear in a lambda body. When a
        ``rescue_modifier`` body/default is a ``return`` node, strip the
        ``return`` and use just the value — the enclosing method's implicit
        return handles the actual return.
        """
        if node is not None and node.type == "return":
            arg = node.child_by_field_name("argument")
            if arg is None:
                for child in node.children:
                    if child.type == "argument_list":
                        arg = child
                        break
            if arg:
                if arg.type == "argument_list":
                    exprs = [c for c in arg.children if c.is_named]
                    if len(exprs) == 1:
                        return self.resolve_expression(exprs[0])
                    return ast.Tuple(
                        elts=[self.resolve_expression(c) for c in exprs],
                        ctx=ast.Load(),
                    )
                return self.resolve_expression(arg)
            return ast.Constant(value=None)
        return self.resolve_expression(node)

    def visit_rescue_modifier(self, node: Node) -> ast.expr:
        """``expr rescue default`` → ``_rescue(lambda: expr, default)``.

        If body/default are ``return`` statements (e.g. ``return x rescue
        return false``), the ``return`` is unwrapped to just the value
        expression — Python lambdas can't contain ``return``.
        """
        body_node: Node | None = None
        default_node: Node | None = None
        for child in node.children:
            if child.type == "rescue":
                continue
            if not child.is_named:
                continue
            if body_node is None:
                body_node = child
            else:
                default_node = child
        body_expr = self._unwrap_return_expr(body_node)
        default_expr = (
            self._unwrap_return_expr(default_node)
            if default_node
            else ast.Constant(value=None)
        )
        lambda_node = ast.Lambda(
            args=ast.arguments(
                posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[]
            ),
            body=body_expr,
        )
        return ast.Call(
            func=ast.Name(id="_rescue", ctx=ast.Load()),
            args=[lambda_node, default_expr],
            keywords=[],
        )

    def visit_break(self, node: Node) -> ast.stmt:
        """``break`` — in a block, raises ``BreakFromBlock``; otherwise ``ast.Break``."""
        if "block" in self._context_stack:
            return ast.Raise(
                exc=ast.Call(
                    func=ast.Name(id="BreakFromBlock", ctx=ast.Load()),
                    args=[],
                    keywords=[],
                )
            )
        return ast.Break()

    def visit_yield(self, node: Node) -> ast.stmt:
        """``yield args`` — call the block (``_yield_block``) as a statement."""
        return ast.Expr(value=self.resolve_expression(node))

    def visit_next(self, node: Node) -> ast.stmt:
        """``next`` — in a block, raises ``NextFromBlock``; otherwise ``ast.Continue``."""
        if "block" in self._context_stack:
            return ast.Raise(
                exc=ast.Call(
                    func=ast.Name(id="NextFromBlock", ctx=ast.Load()),
                    args=[],
                    keywords=[],
                )
            )
        return ast.Continue()

    def visit_alias(self, node: Node) -> ast.Assign:
        """``alias new old`` — create an alias by copying the old method.

        In a class body: ``new = locals().get('old') or getattr(_base_Class, 'old')``.
        At top level: ``new = old``.
        """
        new_name_node = node.children[1]
        old_name_node = node.children[2]

        new_name = self.sanitize_name(self.get_text(new_name_node).lstrip(":"))
        old_name_str = self.get_text(old_name_node).lstrip(":")
        old_name = self.sanitize_name(old_name_str)

        if old_name == "initialize":
            old_name = "__init__"
        if new_name == "initialize":
            new_name = "__init__"

        t_new = ast.Name(id=new_name, ctx=ast.Store())

        if self.current_class_name:
            base_var = f"_base_{self.current_class_name}"

            val_locals = ast.Call(
                func=ast.Attribute(
                    value=ast.Call(
                        func=ast.Name(id="locals", ctx=ast.Load()), args=[], keywords=[]
                    ),
                    attr="get",
                    ctx=ast.Load(),
                ),
                args=[ast.Constant(value=old_name)],
                keywords=[],
            )

            val_base = ast.Call(
                func=ast.Name(id="getattr", ctx=ast.Load()),
                args=[
                    ast.Name(id=base_var, ctx=ast.Load()),
                    ast.Constant(value=old_name),
                    ast.Constant(value=None),
                ],
                keywords=[],
            )

            value = ast.BoolOp(op=ast.Or(), values=[val_locals, val_base])
            return ast.Assign(targets=[t_new], value=value)
        else:
            return ast.Assign(
                targets=[t_new], value=ast.Name(id=old_name, ctx=ast.Load())
            )

    def visit_range(self, node: Node) -> ast.Call:
        """``0..10`` (inclusive) or ``0...10`` (exclusive) → ``range(0, 11)`` / ``range(0, 10)``."""
        left = self.resolve_expression(node.children[0])
        right = self.resolve_expression(node.children[2])
        op = self.get_text(node.children[1])
        if op == "...":
            pass  # Exclusive: range(left, right) as-is
        else:
            right = ast.BinOp(left=right, op=ast.Add(), right=ast.Constant(value=1))
        return ast.Call(
            func=ast.Name(id="range", ctx=ast.Load()), args=[left, right], keywords=[]
        )
