"""SnakeOilTranspiler base: shared state, infrastructure, and helpers.

Holds ``__init__`` (parser + context stacks), ``compile_file`` (the entry
point), the ``walk``/``visit_default`` dispatch, and the shared helpers
(``sanitize_name``, ``get_text``, ``_collect_locals``, ``_collect_class_constants``,
``_block_to_lambda``, ``_contains_self``) used by both statement visitors and
the expression resolver."""

from __future__ import annotations

import ast

import tree_sitter_ruby as tsruby
from tree_sitter import Language, Node, Parser

from . import util

# Type alias for the return type of walk() and visit_* methods.
# A visitor may return:
#   - ast.stmt          — a single statement
#   - list[ast.stmt]    — multiple statements (e.g. assign_base + class_def)
#   - ast.expr          — a bare expression (wrapped in ast.Expr by callers)
#   - None              — nothing to emit (e.g. comments)
WalkResult = ast.stmt | list[ast.stmt] | ast.expr | None


class SnakeOilTranspilerBase:
    """Base class holding transpiler state and shared infrastructure.

    Subclassed by mixins (_StatementVisitors, _ExpressionResolver) that add
    visit_* and resolve_expression methods. Combined as SnakeOilTranspiler.
    """

    def __init__(self) -> None:
        self.language: Language = Language(tsruby.language())
        self.parser: Parser = Parser(self.language)
        self._block_counter: int = 0
        # Context stack: tracks what we're inside ('module', 'class', 'method',
        # 'static-method', 'block', 'singleton_class').
        self._context_stack: list[str] = []
        self.current_class_name: str | None = None
        # Stack of enclosing class/module names (for nested constant resolution).
        self._class_name_stack: list[str] = []
        # Stack of sets of local variable names per method (for implicit-self disambiguation).
        self._local_scope: list[set[str]] = []
        # Current method's parameter names (for `super` forwarding).
        self._current_method_params: list[str] = []
        self._current_method_vararg: str | None = None
        # Current method's Python name (for `super` — calls parent's same method).
        self._current_method_name: str = "__init__"
        # class name -> set of constant names defined at class-body level (persists across files).
        self._class_constants: dict[str, set[str]] = {}
        # class name -> set of included module names (for constant resolution).
        self._class_includes: dict[str, set[str]] = {}
        # Stack of sets: constants defined in the body currently being walked.
        self._current_body_constants: list[set[str]] = []
        # Source code bytes of the file being compiled (set by compile_file).
        self.code: bytes = b""
        # Filename of the file being compiled (for logging).
        self.current_file: str | None = None
        # Whether the current method uses yield (set by resolve_expression).
        self._uses_yield: bool = False
        # Stack of booleans, one per method being transpiled. Set to True when a
        # `return` inside a block is emitted (raise ReturnFromBlock); the method
        # body is then wrapped in a try/except ReturnFromBlock to perform the
        # real return. See visit_method / visit_return in _statements.py.
        self._method_block_return: list[bool] = []

    @property
    def _in_method(self) -> bool:
        """True if currently inside a method or static-method body.

        Ruby's implicit-self and constant-resolution rules differ between
        class-body and method-body context. Several expression handlers check
        this; centralizing it avoids each recomputing the same ``any(...)``.
        """
        return any(c in ("method", "static-method") for c in self._context_stack)

    def compile_to_body(self, code: bytes) -> list[ast.stmt]:
        """Parse Ruby source bytes and return the transpiled Python statement list."""
        self.code = code

        tree = self.parser.parse(code)

        body: list[ast.stmt] = []
        results: WalkResult = self.walk(tree.root_node)
        if isinstance(results, list):
            body.extend(r for r in results if isinstance(r, ast.stmt))
        elif isinstance(results, ast.stmt):
            body.append(results)
        elif isinstance(results, ast.expr):
            body.append(ast.Expr(value=results))

        ast.fix_missing_locations(ast.Module(body=body, type_ignores=[]))
        return body

    def compile_source(self, code: bytes) -> str:
        """Parse Ruby source bytes and return transpiled Python source code."""
        body = self.compile_to_body(code)
        module = ast.Module(body=body, type_ignores=[])
        ast.fix_missing_locations(module)
        return "# Transpiled by SnakeOil\n" + ast.unparse(module)

    def compile_file(self, filepath: str) -> str:
        """Parse a Ruby file and return transpiled Python source code."""
        self.current_file = filepath
        with open(filepath, "rb") as f:
            return self.compile_source(f.read())

    def walk(self, node: Node) -> WalkResult:
        """Dispatch to ``visit_<node.type>`` if it exists, else ``visit_default``."""
        handler = getattr(self, f"visit_{node.type}", self.visit_default)
        return handler(node)

    def _implicit_return(self, body: list[ast.stmt]) -> None:
        """Convert the trailing expression of a method body to a return.

        Recurses into ``if``/``elif``/``else`` branches so the last expression
        in each branch is returned (Ruby implicit return idiom).
        """
        if not body:
            return
        last = body[-1]
        if isinstance(last, ast.Expr):
            body[-1] = ast.Return(value=last.value)
        elif (
            isinstance(last, ast.Assign)
            and last.targets
            and isinstance(last.targets[0], ast.Name)
        ):
            body.append(ast.Return(value=ast.Name(id=last.targets[0].id, ctx=ast.Load())))
        elif isinstance(last, ast.AugAssign) and isinstance(
            last.target, ast.Name
        ):
            body.append(ast.Return(value=ast.Name(id=last.target.id, ctx=ast.Load())))
        elif isinstance(last, ast.If):
            self._implicit_return(last.body)
            if last.orelse:
                self._implicit_return(last.orelse)
        elif isinstance(last, ast.Try):
            # ``||=`` / ``&&=`` on a plain variable/attribute compile to a
            # try/except whose body is an ast.Assign; return the assigned target.
            # For subscript ``||=`` (where body is ``ast.Expr(_aset(...))``) or
            # general ``begin ... rescue ... end`` blocks, recurse into try and
            # except bodies so each branch returns its final expression.
            if (
                last.body
                and isinstance(last.body[-1], ast.Assign)
                and last.body[-1].targets
            ):
                import copy

                target = copy.deepcopy(last.body[-1].targets[0])
                target.ctx = ast.Load()
                body.append(ast.Return(value=target))
            else:
                self._implicit_return(last.body)
                for handler in last.handlers:
                    self._implicit_return(handler.body)

    def visit_default(self, node: Node) -> WalkResult:
        """Default visitor: recursively walk named children and collect results."""
        if not node.is_named:
            return None

        # ``body_statement`` with a ``rescue``/``ensure`` child is Ruby's
        # implicit-begin pattern (method body with rescue, no explicit ``begin``).
        # Delegate to ``visit_begin`` so it builds a try/except instead of
        # decomposing the rescue clause into bare statements.
        if node.type == "body_statement":
            for child in node.children:
                if child.type in ("rescue", "ensure"):
                    return self.visit_begin(node)

        results: list[ast.stmt | ast.expr] = []
        for child in node.children:
            if child.type == "comment":
                continue
            res = self.walk(child)
            if res:
                if isinstance(res, list):
                    results.extend(res)
                else:
                    results.append(res)
        return results

    def visit_comment(self, node: Node) -> None:
        """Comments are dropped (Python comments are added separately if needed)."""
        return None

    def _contains_self(self, tree: ast.AST | None) -> bool:
        """Check if an AST subtree contains a ``self`` reference.

        Thin wrapper around :func:`util.contains_self`.
        """
        return util.contains_self(tree)

    def _find_nonlocal_vars(
        self, body: list[ast.stmt], enclosing_scope: set[str]
    ) -> list[str]:
        """Find variables assigned in *body* that are in *enclosing_scope*.

        Thin wrapper around :func:`util.find_nonlocal_vars`.
        """
        return util.find_nonlocal_vars(body, enclosing_scope)

    def _collect_locals(self, node: Node | None, scope: set[str]) -> None:
        """Pre-scan a method body for locally-assigned variables.

        Populates *scope* with the names of variables assigned in *node*
        (assignments, for-loop vars, block params). Does NOT descend into
        nested definitions (methods/classes have their own scope).
        """
        if node is None:
            return
        # Don't descend into nested definitions (they have their own scope)
        if node.type in (
            "method",
            "singleton_method",
            "class",
            "module",
            "singleton_class",
        ):
            return
        # Blocks have their own scope — don't descend into them.
        # Block-local variables are tracked by the block's own _collect_locals
        # call in visit_call_with_block. Descending here would add block
        # locals to the parent scope, causing false `nonlocal` declarations.
        if node.type in ("do_block", "block"):
            return
        if node.type in ("assignment", "operator_assignment"):
            left = node.child_by_field_name("left")
            if left:
                if left.type == "identifier":
                    scope.add(self.sanitize_name(self.get_text(left)))
                elif left.type == "left_assignment_list":
                    for c in left.children:
                        if c.type == "identifier":
                            scope.add(self.sanitize_name(self.get_text(c)))
        elif node.type == "for":
            for child in node.children:
                if child.type == "identifier":
                    scope.add(self.sanitize_name(self.get_text(child)))
                    break
        elif node.type == "rescue":
            # ``rescue => e`` binds the exception to a local variable.
            for child in node.children:
                if child.type == "exception_variable":
                    for ev in child.children:
                        if ev.is_named and ev.type == "identifier":
                            scope.add(self.sanitize_name(self.get_text(ev)))
        for child in node.children:
            if child.is_named:
                self._collect_locals(child, scope)

    def _collect_class_constants(
        self, body_node: Node | None, class_name: str
    ) -> set[str]:
        """Pre-scan a class/module body for constant assignments (including inside
        class-level ``if``/``case`` blocks, without descending into methods or
        nested classes).
        """
        this_body: set[str] = set()
        if not body_node:
            return this_body
        if class_name not in self._class_constants:
            self._class_constants[class_name] = set()

        def _scan(node: Node) -> None:
            for child in node.children:
                if not child.is_named:
                    continue
                if child.type in ("assignment", "operator_assignment"):
                    left = child.child_by_field_name("left")
                    if left and left.type == "constant":
                        cname = self.sanitize_name(self.get_text(left))
                        self._class_constants[class_name].add(cname)
                        this_body.add(cname)
                elif child.type in ("class", "module"):
                    name_node = child.child_by_field_name("name")
                    if name_node and name_node.type == "constant":
                        cname = self.sanitize_name(self.get_text(name_node))
                        self._class_constants[class_name].add(cname)
                        this_body.add(cname)
                elif child.type in ("method", "singleton_method"):
                    name_node = child.child_by_field_name("name")
                    if name_node:
                        mname = self.sanitize_name(self.get_text(name_node))
                        if mname and mname[:1].isupper():
                            self._class_constants[class_name].add(mname)
                        this_body.add(mname)
                elif child.type == "alias":
                    if len(child.children) > 1:
                        raw = self.get_text(child.children[1]).lstrip(":")
                        cname = self.sanitize_name(raw)
                        if cname and cname[:1].isupper():
                            self._class_constants[class_name].add(cname)
                            this_body.add(cname)
                elif child.type == "call":
                    method_node = child.child_by_field_name("method")
                    if method_node and self.get_text(method_node) == "include":
                        args_node = child.child_by_field_name("arguments")
                        if args_node:
                            for arg in args_node.children:
                                if arg.is_named:
                                    raw_name = self.get_text(arg)
                                    mod_name = raw_name.split("::")[-1]
                                    mod_name = self.sanitize_name(mod_name)
                                    if class_name not in self._class_includes:
                                        self._class_includes[class_name] = set()
                                    self._class_includes[class_name].add(mod_name)
                elif child.type not in ("singleton_class",):
                    _scan(child)

        _scan(body_node)
        return this_body

    def _is_class_constant(
        self, class_name: str, name: str, _visited: set[str] | None = None
    ) -> bool:
        """Check if *name* is a constant of *class_name*, an included module, or superclass.

        Recursively walks included modules and superclasses with cycle detection.
        """
        if _visited is None:
            _visited = set()
        if class_name in _visited:
            return False
        _visited.add(class_name)
        if name in self._class_constants.get(class_name, set()):
            return True
        for parent in self._class_includes.get(class_name, set()):
            if self._is_class_constant(parent, name, _visited):
                return True
        return False

    def _block_to_lambda(self, block_node: Node) -> ast.Lambda | None:
        """Convert a Ruby block with a single-expression body to a Python lambda.

        Returns the ``Lambda`` AST node, or ``None`` if the block can't be
        expressed as a single expression (e.g. multi-statement body). Used for
        inline blocks on sub-expression calls like
        ``Array.new(n) {|i| expr}.unshift(x)``.
        """
        params_node = block_node.child_by_field_name("parameters")
        args: list[ast.arg] = []
        post_splat_args: list[ast.arg] = []
        has_splat = False
        if params_node:
            for child in params_node.children:
                if child.type == "splat_parameter":
                    has_splat = True
                elif child.type == "identifier":
                    a = ast.arg(arg=self.sanitize_name(self.get_text(child)))
                    if has_splat:
                        post_splat_args.append(a)
                    else:
                        args.append(a)
        body_node = block_node.child_by_field_name("body")
        if not body_node:
            return None
        children = (
            [c for c in body_node.children if c.is_named and c.type != "comment"]
            if body_node.type in ("block_body", "body_statement")
            else [body_node]
        )
        if len(children) != 1:
            return None
        self._context_stack.append("block")
        # Track block params in _local_scope so the body knows they're locals,
        # not implicit-self method calls (e.g. {|i| i} → lambda i: i, not self.i())
        block_params: set[str] = set()
        for a in args:
            block_params.add(a.arg)
        for a in post_splat_args:
            block_params.add(a.arg)
        self._local_scope.append(block_params)
        try:
            child = children[0]
            # Handle assignment body: has[k] = v → _aset(has, k, v) (returns v)
            if child.type == "assignment":
                left = child.child_by_field_name("left")
                right = child.child_by_field_name("right")
                if left and left.type == "element_reference":
                    # has[k] = v → _aset(has, k, v)
                    named_children = [c for c in left.children if c.is_named]
                    recv = self.resolve_expression(named_children[0])
                    idx = (
                        self.resolve_expression(named_children[1])
                        if len(named_children) > 1
                        else ast.Constant(value=None)
                    )
                    val = self.resolve_expression(right)
                    expr = ast.Call(
                        func=ast.Name(id="_aset", ctx=ast.Load()),
                        args=[recv, idx, val],
                        keywords=[],
                    )
                else:
                    expr = self.resolve_expression(child)
            else:
                expr = self.resolve_expression(child)
        finally:
            self._context_stack.pop()
            self._local_scope.pop()
        if not isinstance(expr, ast.expr):
            return None
        if has_splat and post_splat_args:
            n_post = len(post_splat_args)
            inner_lam = ast.Lambda(
                args=ast.arguments(
                    posonlyargs=[],
                    args=post_splat_args,
                    vararg=None,
                    kwonlyargs=[],
                    kw_defaults=[],
                    defaults=[],
                ),
                body=expr,
            )
            call_inner = ast.Call(
                func=inner_lam,
                args=[
                    ast.Starred(
                        value=ast.Subscript(
                            value=ast.Name(id="_block_extra", ctx=ast.Load()),
                            slice=ast.Slice(
                                lower=ast.Constant(value=-n_post), upper=None
                            ),
                            ctx=ast.Load(),
                        ),
                        ctx=ast.Load(),
                    )
                ],
                keywords=[],
            )
            return ast.Lambda(
                args=ast.arguments(
                    posonlyargs=[],
                    args=args,
                    vararg=ast.arg(arg="_block_extra"),
                    kwonlyargs=[],
                    kw_defaults=[],
                    defaults=[],
                ),
                body=call_inner,
            )
        block_vararg = ast.arg(arg="_block_extra") if (not args or has_splat) else None
        return ast.Lambda(
            args=ast.arguments(
                posonlyargs=[],
                args=args,
                vararg=block_vararg,
                kwonlyargs=[],
                kw_defaults=[],
                defaults=[],
            ),
            body=expr,
        )

    def get_text(self, node: Node | None) -> str:
        """Get the source text of a tree-sitter node (UTF-8 decoded).

        Thin wrapper around :func:`util.get_text`.
        """
        return util.get_text(node)

    def sanitize_name(self, name: str | None) -> str:
        """Convert a Ruby identifier to a valid Python identifier.

        Thin wrapper around :func:`util.sanitize_name`.
        """
        return util.sanitize_name(name)

    # --- Ruby Handlers ---
    # (visit_* statement methods are in _statements.py)
    # (resolve_expression is in _expressions.py)
