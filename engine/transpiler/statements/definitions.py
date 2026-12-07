"""Definition statement visitors: class/module/method/singleton_class/alias.

These build the class-reopening pattern (``_base_X = globals().get('X', ...)``;
``class X(_base_X): ...``; ``_reopen_class``), method definitions (with
implicit return, deferred defaults, yield param, block-return catching), and
aliases. Mixed into ``_StatementVisitors``.
"""

from __future__ import annotations

import ast

from tree_sitter import Node

from ..base import WalkResult


class _DefinitionStatements:
    """Mixin: class/module/method/alias ``visit_*`` methods for ``SnakeOilTranspiler``."""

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
        if obj_name:
            this_body = self._collect_class_constants(body_node, obj_name)
            self._current_body_constants.append(this_body)
        elif self.current_class_name:
            this_body = self._collect_class_constants(body_node, self.current_class_name)
            if self._current_body_constants:
                self._current_body_constants[-1].update(this_body)
        body: list[ast.stmt] = []
        if body_node:
            res = self.walk(body_node)
            if isinstance(res, list):
                body.extend(r for r in res if isinstance(r, ast.stmt))
            elif isinstance(res, ast.stmt):
                body.append(res)

        self._context_stack.pop()
        if obj_name:
            self._current_body_constants.pop()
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

    @staticmethod
    def _emit_base_assign(
        name: str, base_expr: ast.expr, prev_class_name: str | None
    ) -> list[ast.stmt]:
        """Emit ``_base_<name> = ...`` (and publish to ``globals()`` when nested)."""
        base_var_name = f"_base_{name}"
        if prev_class_name:
            prev_base = f"_base_{prev_class_name}"
            lookup: ast.expr = ast.BoolOp(
                op=ast.Or(),
                values=[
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
                        args=[ast.Constant(value=name)],
                        keywords=[],
                    ),
                    ast.Call(
                        func=ast.Name(id="getattr", ctx=ast.Load()),
                        args=[
                            ast.Name(id=prev_base, ctx=ast.Load()),
                            ast.Constant(value=name),
                            base_expr,
                        ],
                        keywords=[],
                    ),
                ],
            )
            assign_local = ast.Assign(
                targets=[ast.Name(id=base_var_name, ctx=ast.Store())],
                value=lookup,
            )
            publish_global = ast.Assign(
                targets=[
                    ast.Subscript(
                        value=ast.Call(
                            func=ast.Name(id="globals", ctx=ast.Load()),
                            args=[],
                            keywords=[],
                        ),
                        slice=ast.Constant(value=base_var_name),
                        ctx=ast.Store(),
                    )
                ],
                value=ast.Name(id=base_var_name, ctx=ast.Load()),
            )
            return [assign_local, publish_global]

        return [
            ast.Assign(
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
        ]

    def visit_module(self, node: Node) -> WalkResult:
        """Handle ``module Name`` or scoped ``module A::B``.

        Produces the class-reopening pattern:
        ``_base_X = globals().get('X', object); class X(_base_X): ...``

        For scoped modules (``module A::B``), reopens A and defines B nested
        inside so ``A::B`` references (→ ``A.B``) work.
        """
        self._context_stack.append("module")
        name_node = node.child_by_field_name("name")
        name = self.sanitize_name(self.get_text(name_node))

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

        body_node = node.child_by_field_name("body")
        this_body = self._collect_class_constants(body_node, name)
        if scoped_chain is not None:
            leaf = scoped_chain[-1]
            self._class_constants.setdefault(leaf, set()).update(
                self._class_constants.get(name, set())
            )
            if leaf != name:
                self._class_includes.setdefault(name, set()).add(leaf)
                self._class_includes.setdefault(leaf, set()).add(name)
        prev_class_name = self.current_class_name
        self.current_class_name = name
        self._class_name_stack.append(name)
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
        self.current_class_name = prev_class_name
        self._context_stack.pop()
        if not body:
            body = [ast.Pass()]

        base_var_name = f"_base_{name}"
        base_stmts = self._emit_base_assign(
            name, ast.Name(id="RubyObject", ctx=ast.Load()), prev_class_name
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
            return [*base_stmts, class_def, reopen_assign, register_call]
        return [*base_stmts, class_def, reopen_assign]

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

        if scoped_chain is not None and len(scoped_chain) >= 2:
            leaf = scoped_chain[-1]
            if leaf != name:
                self._class_includes.setdefault(name, set()).add(leaf)
                self._class_includes.setdefault(leaf, set()).add(name)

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
            elif prev_class_name and "::" not in sc_text:
                prev_base = f"_base_{prev_class_name}"
                bases.append(
                    ast.BoolOp(
                        op=ast.Or(),
                        values=[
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
                                args=[ast.Constant(value=sc_name)],
                                keywords=[],
                            ),
                            ast.Call(
                                func=ast.Name(id="getattr", ctx=ast.Load()),
                                args=[
                                    ast.Name(id=prev_base, ctx=ast.Load()),
                                    ast.Constant(value=sc_name),
                                    ast.Constant(value=None),
                                ],
                                keywords=[],
                            ),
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
                                    ast.Name(id="RubyObject", ctx=ast.Load()),
                                ],
                                keywords=[],
                            ),
                        ],
                    )
                )
            else:
                bases.append(ast.Name(id=sc_name, ctx=ast.Load()))
            if sc_name and sc_name != name:
                self._class_includes.setdefault(name, set()).add(sc_name)

        # Class Reopening / Base Handling
        # Default base is RubyObject (returns nil for unset @var). When
        # reopening, globals().get('X', RubyObject) picks up the prior def.
        base_expr = bases[0] if bases else ast.Name(id="RubyObject", ctx=ast.Load())
        base_var_name = f"_base_{name}"
        base_stmts = self._emit_base_assign(name, base_expr, prev_class_name)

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
            return [*base_stmts, class_def, reopen_assign, register_call]
        return [*base_stmts, class_def, reopen_assign]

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
        is_toplevel = self.current_class_name is None and not is_static

        self._context_stack.append(
            "toplevel-func"
            if is_toplevel
            else ("static-method" if is_static else "method")
        )
        # Track whether a block in this method uses `return` (→ ReturnFromBlock);
        # if so, the body is wrapped in a catching try/except at method close.
        self._method_block_return.append(False)

        args: list[ast.arg] = [] if is_toplevel else [ast.arg(arg="self")]
        local_scope: set[str] = set()
        self._local_scope.append(local_scope)

        defaults: list[ast.expr] = []
        deferred_defaults: list[tuple[str, ast.expr]] = []
        vararg: ast.arg | None = None
        kwonlyargs: list[ast.arg] = []
        kw_defaults: list[ast.expr | None] = []
        splat_block_extract: tuple[str, str] | None = None
        params_node = node.child_by_field_name("parameters")
        if params_node:
            for child in params_node.children:
                if child.type == "identifier":
                    pname = self.sanitize_name(self.get_text(child))
                    args.append(ast.arg(arg=pname))
                    local_scope.add(pname)
                elif child.type == "optional_parameter":
                    p_name = self.sanitize_name(self.get_text(child.children[0]))
                    p_val = self.resolve_expression(child.children[2])
                    args.append(ast.arg(arg=p_name))
                    refs_param = any(
                        isinstance(n, ast.Name) and n.id in local_scope
                        for n in ast.walk(p_val)
                    )
                    local_scope.add(p_name)
                    if not isinstance(p_val, ast.Constant) or self._contains_self(p_val) or refs_param:
                        # Ruby evaluates defaults fresh on every call (so `def f(a = [])`
                        # creates a new Array each call and `def f(x = @y)` reads self).
                        defaults.append(ast.Name(id="_UNSET", ctx=ast.Load()))
                        deferred_defaults.append((p_name, p_val))
                    else:
                        defaults.append(p_val)
                elif child.type == "splat_parameter":
                    # *args or bare unnamed * — extract identifier name or use _anon_args
                    id_node = child.child_by_field_name("name")
                    if id_node is None:
                        for c in child.children:
                            if c.type == "identifier":
                                id_node = c
                                break
                    vname = (
                        self.sanitize_name(self.get_text(id_node))
                        if id_node is not None
                        else "_anon_args"
                    )
                    vararg = ast.arg(arg=vname)
                    local_scope.add(vname)
                elif child.type == "block_parameter":
                    # &block — optional trailing block argument.
                    id_node = child.child_by_field_name("name")
                    if id_node is None:
                        for c in child.children:
                            if c.type == "identifier":
                                id_node = c
                                break
                    if id_node is not None:
                        bname = self.sanitize_name(self.get_text(id_node))
                        if vararg is not None:
                            kwonlyargs.append(ast.arg(arg=bname))
                            kw_defaults.append(ast.Constant(value=None))
                            splat_block_extract = (vararg.arg, bname)
                        else:
                            args.append(ast.arg(arg=bname))
                            defaults.append(ast.Constant(value=None))
                        local_scope.add(bname)

        body_node = node.child_by_field_name("body")
        body: list[ast.stmt] = []
        param_names = set(local_scope)
        # Add locally-assigned variables so bare identifiers resolve to locals
        # instead of implicit self.method() calls.
        if body_node:
            self._collect_locals(body_node, local_scope)
        method_locals = local_scope - param_names - {"self", "_"}
        self._current_method_params = [
            arg.arg for arg in (args if is_toplevel else args[1:])
        ]
        self._current_method_vararg = vararg.arg if vararg is not None else None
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
        has_block_return = self._method_block_return.pop()

        # Inject deferred default-value assignments at the start of the body
        if deferred_defaults:
            prelude: list[ast.stmt] = []
            for p_name, p_val in deferred_defaults:
                prelude.append(
                    ast.If(
                        test=ast.Compare(
                            left=ast.Name(id=p_name, ctx=ast.Load()),
                            ops=[ast.Is()],
                            comparators=[ast.Name(id="_UNSET", ctx=ast.Load())],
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

        # In Ruby, `*args` is always a mutable `Array` (supports `a[0] = ...`,
        # `a.shift`, `a.empty?`, etc.). Convert the Python tuple after any `&b` pop.
        if vararg is not None:
            body = [
                ast.Assign(
                    targets=[ast.Name(id=vararg.arg, ctx=ast.Store())],
                    value=ast.Call(
                        func=ast.Name(id="Array", ctx=ast.Load()),
                        args=[ast.Name(id=vararg.arg, ctx=ast.Load())],
                        keywords=[],
                    ),
                )
            ] + body

        # If `def foo(*a, &b)`, pop a trailing callable block from `*a` into `b`.
        if splat_block_extract is not None:
            vname, bname = splat_block_extract
            extract_stmt = ast.If(
                test=ast.BoolOp(
                    op=ast.And(),
                    values=[
                        ast.Compare(
                            left=ast.Name(id=bname, ctx=ast.Load()),
                            ops=[ast.Is()],
                            comparators=[ast.Constant(value=None)],
                        ),
                        ast.Name(id=vname, ctx=ast.Load()),
                        ast.Call(
                            func=ast.Name(id="_is_block", ctx=ast.Load()),
                            args=[
                                ast.Subscript(
                                    value=ast.Name(id=vname, ctx=ast.Load()),
                                    slice=ast.Constant(value=-1),
                                    ctx=ast.Load(),
                                )
                            ],
                            keywords=[],
                        ),
                    ],
                ),
                body=[
                    ast.Assign(
                        targets=[ast.Name(id=bname, ctx=ast.Store())],
                        value=ast.Subscript(
                            value=ast.Name(id=vname, ctx=ast.Load()),
                            slice=ast.Constant(value=-1),
                            ctx=ast.Load(),
                        ),
                    ),
                    ast.Assign(
                        targets=[ast.Name(id=vname, ctx=ast.Store())],
                        value=ast.Subscript(
                            value=ast.Name(id=vname, ctx=ast.Load()),
                            slice=ast.Slice(lower=None, upper=ast.Constant(value=-1)),
                            ctx=ast.Load(),
                        ),
                    ),
                ],
                orelse=[],
            )
            body = [extract_stmt] + body

        # If the method uses yield, add _yield_block=None parameter
        if self._uses_yield:
            if vararg is not None:
                kwonlyargs.append(ast.arg(arg="_yield_block"))
                kw_defaults.append(ast.Constant(value=None))
                body = [
                    ast.If(
                        test=ast.BoolOp(
                            op=ast.And(),
                            values=[
                                ast.Compare(
                                    left=ast.Name(id="_yield_block", ctx=ast.Load()),
                                    ops=[ast.Is()],
                                    comparators=[ast.Constant(value=None)],
                                ),
                                ast.Name(id=vararg.arg, ctx=ast.Load()),
                                ast.Call(
                                    func=ast.Name(id="_is_block", ctx=ast.Load()),
                                    args=[
                                        ast.Subscript(
                                            value=ast.Name(
                                                id=vararg.arg, ctx=ast.Load()
                                            ),
                                            slice=ast.Constant(value=-1),
                                            ctx=ast.Load(),
                                        )
                                    ],
                                    keywords=[],
                                ),
                            ],
                        ),
                        body=[
                            ast.Assign(
                                targets=[ast.Name(id="_yield_block", ctx=ast.Store())],
                                value=ast.Subscript(
                                    value=ast.Name(id=vararg.arg, ctx=ast.Load()),
                                    slice=ast.Constant(value=-1),
                                    ctx=ast.Load(),
                                ),
                            ),
                            ast.Assign(
                                targets=[ast.Name(id=vararg.arg, ctx=ast.Store())],
                                value=ast.Subscript(
                                    value=ast.Name(id=vararg.arg, ctx=ast.Load()),
                                    slice=ast.Slice(
                                        lower=None, upper=ast.Constant(value=-1)
                                    ),
                                    ctx=ast.Load(),
                                ),
                            ),
                        ],
                        orelse=[],
                    )
                ] + body
            else:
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

        # Ruby parse-time local hoisting: locals assigned conditionally (inside
        # if/elsif/unless/case/while/rescue) exist as ``nil`` even when the
        # assigning branch isn't taken. Pre-initialize any local that can be
        # read before an unconditional top-level assignment so Python never
        # raises ``UnboundLocalError``.
        if method_locals:
            definitely_assigned: set[str] = set(param_names)
            needs_hoist: list[str] = []
            seen_hoist: set[str] = set()
            for stmt in body:
                if isinstance(stmt, ast.Assign):
                    for n in ast.walk(stmt.value):
                        if (
                            isinstance(n, ast.Name)
                            and isinstance(n.ctx, ast.Load)
                            and n.id in method_locals
                            and n.id not in definitely_assigned
                            and n.id not in seen_hoist
                        ):
                            seen_hoist.add(n.id)
                            needs_hoist.append(n.id)
                    for tgt in stmt.targets:
                        if isinstance(tgt, ast.Name):
                            definitely_assigned.add(tgt.id)
                else:
                    for n in ast.walk(stmt):
                        if (
                            isinstance(n, ast.Name)
                            and isinstance(n.ctx, ast.Load)
                            and n.id in method_locals
                            and n.id not in definitely_assigned
                            and n.id not in seen_hoist
                        ):
                            seen_hoist.add(n.id)
                            needs_hoist.append(n.id)
            if needs_hoist:
                hoist_stmts = [
                    ast.Assign(
                        targets=[ast.Name(id=v, ctx=ast.Store())],
                        value=ast.Constant(value=None),
                    )
                    for v in needs_hoist
                ]
                body = hoist_stmts + body

        decorator_list: list[ast.expr] = []
        if is_static:
            decorator_list.append(
                ast.Call(
                    func=ast.Name(id="_classmethod", ctx=ast.Load()),
                    args=[],
                    keywords=[
                        ast.keyword(
                            arg="prior",
                            value=ast.Call(
                                func=ast.Attribute(
                                    value=ast.Call(
                                        func=ast.Name(id="locals", ctx=ast.Load()),
                                        args=[],
                                        keywords=[],
                                    ),
                                    attr="get",
                                    ctx=ast.Load(),
                                ),
                                args=[ast.Constant(value=name)],
                                keywords=[],
                            ),
                        )
                    ],
                )
            )

        if has_block_return:
            # A block in this method uses `return`, which raises
            # ReturnFromBlock (propagating past iterators). Catch it here and
            # perform the real return. ``__init__`` can't return a value
            # (Python forbids it), so swallow the value there.
            if name == "__init__":
                handler_body: list[ast.stmt] = [ast.Pass()]
            else:
                handler_body = [
                    ast.Return(
                        value=ast.Attribute(
                            value=ast.Name(
                                id="_return_from_block", ctx=ast.Load()
                            ),
                            attr="value",
                            ctx=ast.Load(),
                        )
                    )
                ]
            body = [
                ast.Try(
                    body=body,
                    handlers=[
                        ast.ExceptHandler(
                            type=ast.Name(id="ReturnFromBlock", ctx=ast.Load()),
                            name="_return_from_block",
                            body=handler_body,
                        )
                    ],
                    orelse=[],
                    finalbody=[],
                )
            ]

        res = ast.FunctionDef(
            name=name,
            args=ast.arguments(
                posonlyargs=[],
                args=args,
                vararg=vararg,
                kwonlyargs=kwonlyargs,
                kw_defaults=kw_defaults,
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
            # Python name-mangles class-body identifiers starting with `__`
            # (and not ending with `__`) to `_<ClassName>__name`.
            if old_name.startswith("__") and not old_name.endswith("__"):
                cls_prefix = self.current_class_name.lstrip("_")
                lookup_name = f"_{cls_prefix}{old_name}" if cls_prefix else old_name
            else:
                lookup_name = old_name

            val_locals = ast.Call(
                func=ast.Attribute(
                    value=ast.Call(
                        func=ast.Name(id="locals", ctx=ast.Load()), args=[], keywords=[]
                    ),
                    attr="get",
                    ctx=ast.Load(),
                ),
                args=[ast.Constant(value=lookup_name)],
                keywords=[],
            )

            val_base = ast.Call(
                func=ast.Name(id="getattr", ctx=ast.Load()),
                args=[
                    ast.Name(id=base_var, ctx=ast.Load()),
                    ast.Constant(value=lookup_name),
                    ast.Constant(value=None),
                ],
                keywords=[],
            )

            values: list[ast.expr] = [val_locals, val_base]
            if lookup_name != old_name:
                values.append(
                    ast.Call(
                        func=ast.Name(id="getattr", ctx=ast.Load()),
                        args=[
                            ast.Name(id=base_var, ctx=ast.Load()),
                            ast.Constant(value=old_name),
                            ast.Constant(value=None),
                        ],
                        keywords=[],
                    )
                )

            value = ast.BoolOp(op=ast.Or(), values=values)
            return ast.Assign(targets=[t_new], value=value)
        else:
            return ast.Assign(
                targets=[t_new], value=ast.Name(id=old_name, ctx=ast.Load())
            )
