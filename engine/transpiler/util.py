"""Standalone utility functions for the transpiler.

These are pure helpers that don't depend on transpiler state. ``base.py``
keeps thin ``self.X`` wrappers around them so existing call sites
(``self.sanitize_name(...)``, ``self.get_text(...)``, etc.) keep working.
"""

from __future__ import annotations

import ast

from tree_sitter import Node


def get_text(node: Node | None) -> str:
    """Get the source text of a tree-sitter node (UTF-8 decoded)."""
    if node is None:
        return ""
    return node.text.decode("utf-8")


# Python reserved keywords that can't be used as identifiers.
_PYTHON_KEYWORDS = frozenset(
    {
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
)


def sanitize_name(name: str | None) -> str:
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
    if name == "<=>":
        return "_spaceship"
    if name == "+":
        return "__add__"
    if name == "-":
        return "__sub__"
    if name == "*":
        return "__mul__"
    if name == "/":
        return "__truediv__"
    if name == "%":
        return "__mod__"
    if name == "**":
        return "__pow__"
    if name == "<<":
        return "__lshift__"
    if name == ">>":
        return "__rshift__"
    if name == "&":
        return "__and__"
    if name == "|":
        return "__or__"
    if name == "^":
        return "__xor__"
    if name == "-@":
        return "__neg__"
    if name == "+@":
        return "__pos__"
    if name == "~":
        return "__invert__"

    # Handle Ruby class variables @@var
    if name.startswith("@@"):
        name = "cls_" + name[2:]

    # Handle setters: foo= -> set_foo
    if name.endswith("=") and name not in ["==", "!=", ">=", "<="]:
        return "set_" + name[:-1].replace("?", "_is").replace("!", "_bang").replace(
            "::", "__"
        )

    sanitized = name.replace("?", "_is").replace("!", "_bang").replace("::", "__")

    if sanitized and not sanitized.isidentifier():
        sanitized = "".join(c if (c.isalnum() or c == "_") else "_" for c in sanitized)
        if not sanitized or sanitized[0].isdigit():
            sanitized = "_" + sanitized

    if sanitized in _PYTHON_KEYWORDS:
        return sanitized + "_"

    return sanitized


def contains_self(tree: ast.AST | None) -> bool:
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
                if isinstance(item, ast.AST) and contains_self(item):
                    return True
        elif isinstance(val, ast.AST) and contains_self(val):
            return True
    return False


def find_nonlocal_vars(
    body: list[ast.stmt], enclosing_scope: set[str]
) -> list[str]:
    """Find variables assigned in *body* that are in *enclosing_scope*.

    Used to emit ``nonlocal`` declarations in block functions so they can
    modify variables from the enclosing method scope (Ruby blocks capture
    by reference). Does NOT descend into nested function definitions.
    """
    nonlocal_vars: set[str] = set()

    def scan(node: ast.AST) -> None:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if (
                    isinstance(target, ast.Name)
                    and target.id in enclosing_scope
                ):
                    nonlocal_vars.add(target.id)
        elif isinstance(node, ast.AugAssign):
            if (
                isinstance(node.target, ast.Name)
                and node.target.id in enclosing_scope
            ):
                nonlocal_vars.add(node.target.id)
        elif isinstance(node, ast.NamedExpr):  # walrus :=
            if node.target.id in enclosing_scope:
                nonlocal_vars.add(node.target.id)
        # Don't descend into nested functions (they have their own scope)
        if not isinstance(
            node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)
        ):
            for child in ast.iter_child_nodes(node):
                scan(child)

    for stmt in body:
        scan(stmt)
    return sorted(nonlocal_vars)
