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
        # Whether the current method uses yield (set by resolve_expression).
        self._uses_yield: bool = False

    def compile_file(self, filepath: str) -> str:
        """Parse a Ruby file and return transpiled Python source code."""
        with open(filepath, "rb") as f:
            self.code = f.read()

        tree = self.parser.parse(self.code)

        body: list[ast.stmt] = []
        results: WalkResult = self.walk(tree.root_node)
        if isinstance(results, list):
            body.extend(r for r in results if isinstance(r, ast.stmt))
        elif isinstance(results, ast.stmt):
            body.append(results)
        elif isinstance(results, ast.expr):
            body.append(ast.Expr(value=results))

        module = ast.Module(body=body, type_ignores=[])
        ast.fix_missing_locations(module)

        return "# Transpiled by SnakeOil\n" + ast.unparse(module)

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
        elif isinstance(last, ast.If):
            self._implicit_return(last.body)
            if last.orelse:
                self._implicit_return(last.orelse)

    def visit_default(self, node: Node) -> WalkResult:
        """Default visitor: recursively walk named children and collect results."""
        if not node.is_named:
            return None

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

        Used to detect whether a method parameter default value references
        ``self`` (Ruby evaluates defaults at call time; such defaults must be
        deferred into the method body).
        """
        if tree is None:
            return False
        if isinstance(tree, ast.Name) and tree.id == "self":
            return True
        for _field, val in ast.iter_fields(tree):
            if isinstance(val, list):
                for item in val:
                    if isinstance(item, ast.AST) and self._contains_self(item):
                        return True
            elif isinstance(val, ast.AST) and self._contains_self(val):
                return True
        return False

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
        elif node.type in ("do_block", "block"):
            params = node.child_by_field_name("parameters")
            if params:
                for c in params.children:
                    if c.type == "identifier":
                        scope.add(self.sanitize_name(self.get_text(c)))
        for child in node.children:
            if child.is_named:
                self._collect_locals(child, scope)

    def _collect_class_constants(
        self, body_node: Node | None, class_name: str
    ) -> set[str]:
        """Pre-scan a class/module body for top-level constant assignments.

        Persists across files so reopened classes can resolve constants defined
        earlier. Returns the set of constants defined in THIS body (so callers
        can avoid routing same-body references through ``_base_X``, which would
        fail on a first definition).
        """
        this_body: set[str] = set()
        if not body_node:
            return this_body
        if class_name not in self._class_constants:
            self._class_constants[class_name] = set()
        for child in body_node.children:
            if not child.is_named:
                continue
            # Only top-level assignments and nested class/module defs
            # (don't descend into methods)
            if child.type == "assignment":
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
                # Track method names defined in this body (for self.method calls)
                name_node = child.child_by_field_name("name")
                if name_node:
                    mname = self.sanitize_name(self.get_text(name_node))
                    this_body.add(mname)
            elif child.type == "call":
                # Track include ModuleName relationships for constant resolution
                method_node = child.child_by_field_name("method")
                if method_node and self.get_text(method_node) == "include":
                    args_node = child.child_by_field_name("arguments")
                    if args_node:
                        for arg in args_node.children:
                            if arg.is_named:
                                raw_name = self.get_text(arg)
                                # Extract last component BEFORE sanitizing:
                                # Rokan::Game_Start_Command -> Game_Start_Command
                                mod_name = raw_name.split("::")[-1]
                                mod_name = self.sanitize_name(mod_name)
                                if class_name not in self._class_includes:
                                    self._class_includes[class_name] = set()
                                self._class_includes[class_name].add(mod_name)
        return this_body

    def _is_class_constant(self, class_name: str, name: str) -> bool:
        """Check if *name* is a constant of *class_name* or any included module.

        Recursively checks included modules so transitive includes work.
        """
        if name in self._class_constants.get(class_name, set()):
            return True
        for mod in self._class_includes.get(class_name, set()):
            if self._is_class_constant(mod, name):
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
        if params_node:
            for child in params_node.children:
                if child.type == "identifier":
                    args.append(ast.arg(arg=self.sanitize_name(self.get_text(child))))
        body_node = block_node.child_by_field_name("body")
        if not body_node:
            return None
        children = (
            [c for c in body_node.children if c.is_named]
            if body_node.type in ("block_body", "body_statement")
            else [body_node]
        )
        if len(children) != 1:
            return None
        self._context_stack.append("block")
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
        if not isinstance(expr, ast.expr):
            return None
        return ast.Lambda(
            args=ast.arguments(
                posonlyargs=[], args=args, kwonlyargs=[], kw_defaults=[], defaults=[]
            ),
            body=expr,
        )

    def get_text(self, node: Node | None) -> str:
        """Get the source text of a tree-sitter node (UTF-8 decoded)."""
        if node is None:
            return ""
        return node.text.decode("utf-8")

    def sanitize_name(self, name: str | None) -> str:
        """Convert a Ruby identifier to a valid Python identifier.

        Transformations:
        - ``?`` → ``_is``, ``!`` → ``_bang`` (e.g. ``empty?`` → ``empty_is``)
        - ``[]`` → ``__getitem__``, ``[]=`` → ``__setitem__``
        - Operators → dunder names (``==`` → ``__eq__``, etc.)
        - Setters: ``foo=`` → ``set_foo``
        - Class variables: ``@@var`` → ``cls_var``
        - Python keywords: ``class`` → ``class_``
        """
        if name is None:
            return "unknown"
        if name == "[]":
            return "__getitem__"
        if name == "[]=":
            return "__setitem__"
        if name == "!=":
            return "__ne__"
        if name == "==":
            return "__eq__"
        if name == "<":
            return "__lt__"
        if name == ">":
            return "__gt__"
        if name == "<=":
            return "__le__"
        if name == ">=":
            return "__ge__"

        # Handle Ruby class variables @@var
        if name.startswith("@@"):
            name = "cls_" + name[2:]

        # Handle setters: foo= -> set_foo
        if name.endswith("=") and name not in ["==", "!=", ">=", "<="]:
            return "set_" + name[:-1].replace("?", "_is").replace("!", "_bang").replace(
                "::", "__"
            )

        sanitized = name.replace("?", "_is").replace("!", "_bang").replace("::", "__")

        # Handle Python reserved keywords
        python_keywords = {
            "and",
            "or",
            "not",
            "is",
            "in",
            "if",
            "else",
            "elif",
            "while",
            "for",
            "break",
            "continue",
            "return",
            "def",
            "class",
            "try",
            "except",
            "finally",
            "with",
            "as",
            "import",
            "from",
            "pass",
            "raise",
            "yield",
            "lambda",
            "global",
            "nonlocal",
            "del",
            "assert",
            "None",
            "True",
            "False",
        }

        if sanitized in python_keywords:
            return sanitized + "_"

        return sanitized

    # --- Ruby Handlers ---
    # (visit_* statement methods are in _statements.py)
    # (resolve_expression is in _expressions.py)
