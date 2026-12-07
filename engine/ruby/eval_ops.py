"""Ruby dynamic evaluation helpers: ``instance_eval``, ``class_eval``, ``module_eval``, ``define_method``."""

from __future__ import annotations

import sys
from typing import Any


def _is_block(x: Any) -> bool:
    """Return True if *x* is a block/proc callable (not a RubyString/RubyObject with ``__call__``)."""
    import types

    from .metaprogramming import _RubyMethod

    return isinstance(
        x,
        (
            types.FunctionType,
            types.MethodType,
            types.BuiltinFunctionType,
            _RubyMethod,
        ),
    )


def _eval_in_context(code_or_block: Any, target: Any = None, depth: int = 2) -> Any:
    """Shared implementation for string/block ``instance_eval``, ``class_eval``, ``module_eval``."""
    import types

    from .metaprogramming import _classmethod

    frame = sys._getframe(depth)
    if target is None:
        target = frame.f_locals.get("self")
    if _is_block(code_or_block):
        return code_or_block(target) if target is not None else code_or_block()
    if not code_or_block:
        return None
    from engine.transpiler import SnakeOilTranspiler

    transpiler = SnakeOilTranspiler()
    if target is not None:
        transpiler.current_class_name = (
            target.__name__ if isinstance(target, type) else type(target).__name__
        )
    py_code = transpiler.compile_source(str(code_or_block).encode("utf-8"))
    exec_globals = dict(frame.f_globals)
    local_ns: dict[str, Any] = dict(frame.f_locals)
    if target is not None:
        local_ns["self"] = target
    exec(py_code, exec_globals, local_ns)
    if target is not None:
        is_cls = isinstance(target, type)
        for k, v in local_ns.items():
            if k in frame.f_locals or k.startswith("__"):
                continue
            if isinstance(v, types.FunctionType):
                setattr(target, k, _classmethod(v) if is_cls else types.MethodType(v, target))
            else:
                setattr(target, k, v)
    return None


def instance_eval(*args: Any, **kwargs: Any) -> Any:
    """Ruby ``instance_eval`` — evaluates a string or block in the receiver's context."""
    return _eval_in_context(args[0] if args else None, depth=2)


def class_eval(*args: Any, **kwargs: Any) -> Any:
    """Ruby ``class_eval`` — evaluates a string or block in the class's context."""
    return _eval_in_context(args[0] if args else None, depth=2)


def module_eval(*args: Any, **kwargs: Any) -> Any:
    """Ruby ``module_eval`` — evaluates a string or block in the module's context."""
    return _eval_in_context(args[0] if args else None, depth=2)


def define_method(*args: Any, **kwargs: Any) -> Any:
    """Ruby ``define_method`` — no-op stub (dynamic method definition)."""
    pass


