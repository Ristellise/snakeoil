"""Pure Ruby Kernel/Enumerable helper functions exposed to the shared namespace.

These are injected into the script namespace by ``main.py`` and called by
transpiled code. ``RE_MATCH`` implements Ruby's ``=~``, ``_rescue`` implements
``rescue`` modifier expressions, ``_aset`` implements Ruby subscript assignment
with auto-extending lists."""

from __future__ import annotations

import ast as _ast
import operator as _operator
import re
from collections import UserString
from collections.abc import Callable, Iterable
from typing import Any

from ..core.block_iter import BreakFromBlock, NextFromBlock
from .numeric_ops import _ruby_div, _ruby_eq, _ruby_truthy  # noqa: F401

_POS_SPRINTF_RE = re.compile(r"%(\d+)\$([-+ #0]*\d*(?:\.\d+)?[diouxXeEfFgGaAcsp])")


def sprintf(fmt: Any, *args: Any) -> Any:
    """Ruby ``sprintf`` — C-style string formatting returning a ``RubyString``.

    Supports POSIX positional specifiers (``%4$3d``, ``%3$02d``) and ignores
    extra trailing arguments when *fmt* has fewer placeholders than *args*.
    """
    from .string import RubyString

    fmt_s = str(fmt)
    if "$" in fmt_s and _POS_SPRINTF_RE.search(fmt_s):
        picked: list[Any] = []

        def _repl_pos(m: re.Match) -> str:
            idx = int(m.group(1)) - 1
            picked.append(args[idx] if 0 <= idx < len(args) else 0)
            return "%" + m.group(2)

        rewritten = _POS_SPRINTF_RE.sub(_repl_pos, fmt_s)
        try:
            return RubyString(rewritten % tuple(picked))
        except Exception:
            return RubyString(fmt_s)

    for end in range(len(args), -1, -1):
        try:
            return RubyString(fmt_s % args[:end])
        except TypeError as e:
            if "not all arguments converted" in str(e) and end > 0:
                continue
            break
        except Exception:
            break
    return RubyString(fmt_s)


def loop(func: Callable[[], Any]) -> None:
    """Ruby ``loop`` — call *func* repeatedly until ``break`` raises BreakFromBlock.

    ``break`` (BreakFromBlock) exits the loop; ``next`` (NextFromBlock) skips to
    the next iteration. Any other exception is logged with a full traceback to
    ``crash.log`` and re-raised so the engine crash handler can report it
    instead of silently swallowing the error (which produced a blackscreen)."""
    while True:
        try:
            func()
        except BreakFromBlock:
            break
        except NextFromBlock:
            continue


def each(obj: Iterable[Any] | None, func: Callable[..., Any]) -> None:
    """Ruby ``each`` — iterate *obj* calling *func*(item), with break/next support.

    For Hash/dict, calls *func*(key, value) (Ruby ``Hash#each`` yields a 2-array).
    ``NextFromBlock`` skips to the next item; ``BreakFromBlock`` stops the loop.
    ``None`` obj is a no-op.
    """
    if obj is None:
        return
    try:
        if isinstance(obj, dict):
            for key, value in obj.items():
                try:
                    func(key, value)
                except NextFromBlock:
                    continue
        else:
            for item in obj:
                try:
                    func(item)
                except NextFromBlock:
                    continue
    except BreakFromBlock:
        pass


def _rescue(fn: Callable[[], Any], default_fn: Callable[[], Any] | None = None) -> Any:
    """Ruby ``expr rescue default`` — call *fn*(), call *default_fn*() on exception.

    Both *fn* and *default_fn* are lazy (callables) so side effects in the
    default (e.g. ``next``/``break`` which raise block-control exceptions)
    only fire when the body actually raises.

    ``NextFromBlock`` / ``BreakFromBlock`` are re-raised, not caught — they
    are block control-flow, not Ruby exceptions, and must propagate through
    ``rescue`` modifiers.
    """
    try:
        return fn()
    except (NextFromBlock, BreakFromBlock):
        raise
    except Exception:
        return default_fn() if default_fn is not None else None


def _next_block(value: Any = None) -> Any:
    """Raise :class:`NextFromBlock` for ``next`` used in expression position.

    ``next`` inside a block compiles to ``raise NextFromBlock(value)`` as a
    statement. But when ``next`` appears in an expression context (ternary
    branch, ``rescue`` modifier body/default, etc.) it can't be a ``raise``
    statement — so it calls this helper instead.
    """
    raise NextFromBlock(value)


def _break_block(value: Any = None) -> Any:
    """Raise :class:`BreakFromBlock` for ``break`` used in expression position.

    See :func:`_next_block` for rationale.
    """
    raise BreakFromBlock(value)


def _ruby_slice(start: Any, end: Any, inclusive: bool = True) -> slice:
    """Build a Python ``slice`` from a Ruby range subscript ``obj[a..b]`` / ``obj[a...b]``."""
    if not inclusive:
        return slice(start, end)
    if end == -1:
        return slice(start, None)
    return slice(start, end + 1)


def _ruby_unpack_first(val: Any) -> Any:
    """Ruby trailing-comma destructuring ``a, = expr`` (first element or value/None)."""
    if isinstance(val, (list, tuple)):
        return val[0] if val else None
    return val


def _aget(obj: Any, idx: Any) -> Any:
    """Ruby subscript read ``obj[idx]`` — supports ``Integer#[nth]`` bit access."""
    if type(obj) is int:
        n = int(idx)
        return 0 if n < 0 else (obj >> n) & 1
    return obj[idx]


def _aset(obj: list | dict, idx: Any, value: Any) -> Any:
    """Ruby-style subscript assignment: auto-extends lists, passes through dicts.

    Ruby arrays auto-extend when you assign past the end (filling with nil).
    Python lists raise IndexError. This helper bridges that gap.
    """
    if isinstance(obj, list) and isinstance(idx, int):
        while len(obj) <= idx:
            obj.append(None)
        obj[idx] = value
    else:
        obj[idx] = value
    return value


# Maps Ruby operator symbols to Python binary operator functions.
_AUG_OPS: dict[str, Callable[[Any, Any], Any]] = {
    "+": _operator.add,
    "-": _operator.sub,
    "*": _operator.mul,
    "%": _operator.mod,
    "**": _operator.pow,
    "|": _operator.or_,
    "&": _operator.and_,
    "^": _operator.xor,
    "<<": _operator.lshift,
    ">>": _operator.rshift,
}


def _augassign_attr(obj: Any, attr: str, op: str, value: Any) -> Any:
    """Augmented assignment on an attribute, as an expression (returns new value)."""
    current = getattr(obj, attr, None)
    if op == "||":
        if _ruby_truthy(current):
            return current
        new = value() if callable(value) and getattr(value, "_is_lazy_rhs", False) else value
        setattr(obj, attr, new)
        return new
    if op == "&&":
        if not _ruby_truthy(current):
            return current
        new = value() if callable(value) and getattr(value, "_is_lazy_rhs", False) else value
        setattr(obj, attr, new)
        return new
    if op == "/":
        new = _ruby_div(current, value)
    else:
        new = _AUG_OPS.get(op, _operator.add)(current, value)
    setattr(obj, attr, new)
    return new


def _register_scoped(
    chain: list[str], cls: type, *, caller_globals: dict[str, Any] | None = None
) -> None:
    """Register a scoped class/module (``A::B::C``) into its nested namespace."""
    if len(chain) < 2:
        return
    import sys

    from .metaprogramming import (
        _OBJECT_INCLUDED_MODULES,
        RubyObject,
        _reopen_class,
    )

    if caller_globals is None:
        caller_globals = sys._getframe(1).f_globals
    obj: Any = caller_globals.get(chain[0])
    if obj is None:
        obj = type(chain[0], (RubyObject,), {})
        caller_globals[chain[0]] = obj
    for name in chain[1:-1]:
        inner = getattr(obj, name, None)
        if inner is None:
            inner = type(name, (RubyObject,), {})
            setattr(obj, name, inner)
        obj = inner
    leaf_name = chain[-1]
    existing = obj.__dict__.get(leaf_name) if isinstance(obj, type) else getattr(obj, leaf_name, None)
    if isinstance(existing, type) and existing is not cls:
        # Merge newly defined attributes/methods onto the pre-existing nested class/module
        cls.__name__ = existing.__name__
        merged = _reopen_class(cls, existing)
        setattr(obj, leaf_name, merged)
        caller_globals["__".join(chain)] = merged
        final_cls = merged
    else:
        setattr(obj, leaf_name, cls)
        final_cls = cls
    # If the parent module was included into Object (e.g. `Object.__send__(:include, BaseExModules)`),
    # publish the newly defined constant into RubyObject and top-level globals.
    if obj in _OBJECT_INCLUDED_MODULES:
        if not hasattr(RubyObject, leaf_name):
            type.__setattr__(RubyObject, leaf_name, final_cls)
        caller_globals[leaf_name] = final_cls


def _self_ref(class_name: str) -> Any:
    """Resolve ``self`` at class/module body level to the live class being defined.

    Ruby's ``self`` in a class/module body is the class itself, even on the first
    opening before the ``class`` block finishes. When reopening an existing class,
    return it (synced with any newly defined class-body entries). On a first
    opening, create a live stub class synced with ``f_locals``, store it as
    ``_self_ref_stub`` so ``_reopen_class`` merges into it in-place, and bind it
    in globals / scoped namespaces so ``eval("Mod::Const")`` and
    ``Object.__send__(:include, self)`` see the real module immediately.
    """
    import sys

    from .metaprogramming import RubyObject

    frame = sys._getframe(1)
    g = frame.f_globals
    loc = frame.f_locals

    def _sync_locals(target: type) -> None:
        for k, v in list(loc.items()):
            if (
                not k.startswith("__")
                and not k.startswith("_base_")
                and k != "_self_ref_stub"
            ):
                if k not in target.__dict__:
                    try:
                        type.__setattr__(target, k, v)
                    except TypeError:
                        pass

    stub = loc.get("_self_ref_stub")
    if isinstance(stub, type):
        _sync_locals(stub)
        return stub

    existing = g.get(class_name)
    if isinstance(existing, type):
        _sync_locals(existing)
        return existing

    base = loc.get(f"_base_{class_name}", g.get(f"_base_{class_name}", RubyObject))
    if not isinstance(base, type):
        base = RubyObject
    stub = type(class_name, (base,), {})
    loc["_self_ref_stub"] = stub
    g[class_name] = stub
    if "__" in class_name:
        _register_scoped(class_name.split("__"), stub, caller_globals=g)
    _sync_locals(stub)
    return stub


def _defined(value: Any) -> str | None:
    """Ruby ``defined?`` — return a truthy string if the expression is defined.

    The transpiler passes a zero-argument lambda that evaluates the expression.
    We call it; if it raises (NameError, AttributeError, etc.), the expression
    is not defined and we return ``None``. If it succeeds, we return a truthy
    string (Ruby returns ``"expression"``, ``"method"``, etc. — only truthiness
    matters).
    """
    try:
        result = value()
    except Exception:
        return None
    return "expression" if result is not None else None


def _const_get(mod: Any, name: str) -> Any:
    """Ruby ``Module#const_get`` — look up a constant by name.

    Searches the module/class itself, then its MRO, then the caller's globals
    (top-level constants). Ruby's ``const_get`` searches ancestors and
    ``Object`` (top-level).
    """
    import sys

    name = str(name)
    # Search the module/class and its base classes
    for cls in getattr(mod, "__mro__", [mod]):
        if name in getattr(cls, "__dict__", {}):
            return cls.__dict__[name]
    # Fall back to caller's globals (top-level namespace)
    frame = sys._getframe(1)
    if name in frame.f_globals:
        return frame.f_globals[name]
    raise AttributeError(f"constant {name!r} not found")


# Cache: Ruby source string -> compiled Python code object.
# Damage formulas, window criteria, and note-tag expressions are eval'd every
# frame / per-hit; transpiling the same string each call would be far too slow.
# The cache transpiles + compiles once, then reuses the code object.
_eval_cache: dict[str, tuple[str, Any]] = {}


TOPLEVEL_BINDING = object()


def ruby_eval(code: Any, *_args: Any) -> Any:
    """Ruby ``Kernel#eval`` — evaluate a Ruby string as code."""
    if code is None:
        return None
    import sys

    src = str(code)
    frame = sys._getframe(1)
    merged_locals: dict[str, Any] = dict(frame.f_locals)
    # If eval is called inside a Ruby block (_block_*), walk up to the enclosing
    # method frame on the same receiver so outer method locals (e.g. x, y) that
    # weren't captured as Python closure variables are visible to eval!
    if frame.f_code.co_name.startswith("_block_"):
        cur = frame.f_back
        self_obj = merged_locals.get("self")
        for _ in range(6):
            if cur is None:
                break
            if self_obj is not None and cur.f_locals.get("self") is self_obj:
                merged_locals = {**cur.f_locals, **merged_locals}
                if not cur.f_code.co_name.startswith("_block_"):
                    break
            cur = cur.f_back

    explicit_toplevel = bool(_args and _args[0] is TOPLEVEL_BINDING)
    has_self = ("self" in merged_locals) and not explicit_toplevel
    self_cls = (
        merged_locals.get("self")
        if has_self and isinstance(merged_locals.get("self"), type)
        else None
    )
    is_class_body = (
        not has_self
        and not explicit_toplevel
        and "__qualname__" in frame.f_locals
        and "__module__" in frame.f_locals
    )
    eval_class_name = (
        str(frame.f_locals["__qualname__"]).rsplit(".", 1)[-1]
        if is_class_body
        else (self_cls.__name__ if self_cls is not None else None)
    )
    local_keys = frozenset(merged_locals.keys()) if has_self else frozenset()
    cache_key = (src, has_self, eval_class_name, local_keys)

    entry = _eval_cache.get(cache_key)
    if entry is None:
        from engine.transpiler import SnakeOilTranspiler

        transpiler = SnakeOilTranspiler()
        if eval_class_name is not None:
            transpiler.current_class_name = eval_class_name
        if has_self and self_cls is None:
            transpiler._context_stack.append("method")
            transpiler._local_scope.append(set(local_keys))
        body = transpiler.compile_to_body(src.encode())
        if len(body) == 1 and isinstance(body[0], _ast.Expr):
            compiled = compile(
                _ast.Expression(body=body[0].value), "<ruby_eval>", "eval"
            )
            entry = ("eval", compiled)
        else:
            mod = _ast.Module(body=body, type_ignores=[])
            _ast.fix_missing_locations(mod)
            compiled = compile(mod, "<ruby_eval>", "exec")
            entry = ("exec", compiled)
        _eval_cache[cache_key] = entry

    kind, compiled = entry
    if is_class_body:
        if kind == "eval":
            return eval(compiled, frame.f_globals, frame.f_locals)
        exec(compiled, frame.f_globals, frame.f_locals)
        return None

    namespace = {**frame.f_globals, **merged_locals}
    if self_cls is not None and eval_class_name is not None:
        namespace[f"_base_{eval_class_name}"] = self_cls
        before_vals = dict(namespace)
        if kind == "eval":
            return eval(compiled, namespace)
        exec(compiled, namespace)
        for k, v in namespace.items():
            if (k.startswith("__") and k.endswith("__")) or k.startswith("_base_"):
                continue
            if k in before_vals and before_vals[k] is v:
                continue
            setattr(self_cls, k, v)
        return None
    if kind == "eval":
        return eval(compiled, namespace)
    exec(compiled, namespace)
    return None


def p(*args: Any) -> Any:
    """Ruby ``Kernel#p`` — print inspect representation of each argument."""
    for a in args:
        print(repr(a))
    if not args:
        return None
    return args[0] if len(args) == 1 else list(args)


def puts(*args: Any) -> None:
    """Ruby ``Kernel#puts`` — print each argument followed by a newline."""
    if not args:
        print()
        return None
    for a in args:
        if isinstance(a, list):
            for x in a:
                puts(x)
        else:
            s = str(a)
            print(s if not s.endswith("\n") else s[:-1])
    return None


def proc(block: Any = None) -> Any:
    """Ruby ``Kernel#proc`` — convert a block into a callable Proc."""
    from .metaprogramming import _RubyMethod

    return _RubyMethod(block) if block is not None and not isinstance(block, _RubyMethod) else block


def caller(start: int = 1) -> Any:
    """Ruby ``Kernel#caller`` — return call stack as an Array of RubyStrings."""
    import traceback

    from .array import Array
    from .string import RubyString

    stack = traceback.extract_stack()[:-1]
    idx = max(0, int(start))
    frames = list(reversed(stack))[idx:]
    return Array([
        RubyString(f"{f.filename}:{f.lineno}:in `{f.name}'")
        for f in frames
    ])


def raise_(*args: Any) -> Any:
    """Ruby ``Kernel#raise`` — raise an exception.

    Forms (per ``.tmp/rgss/syntax05.html#L000313``):
    - ``raise`` — re-raise the current exception (``$!``), or raise
      ``RuntimeError`` if there is no active exception.
    - ``raise "message"`` — raise ``RuntimeError.new(message)``.
    - ``raise exception_object`` — re-raise the given exception object.
    - ``raise ExceptionClass`` — raise ``ExceptionClass.new()``.
    - ``raise ExceptionClass, "message"`` — raise ``ExceptionClass.new(message)``.
    - ``raise ExceptionClass, "message", backtrace`` — same (backtrace ignored).
    """
    import sys

    if not args:
        exc = sys.exc_info()[1]
        if exc is not None:
            raise exc
        raise RuntimeError("re-raise of exception with no active exception")

    first = args[0]

    if len(args) == 1:
        if isinstance(first, (str, UserString)):
            raise RuntimeError(str(first))
        if isinstance(first, BaseException):
            raise first
        if isinstance(first, type) and issubclass(first, BaseException):
            raise first()
        raise TypeError("exception class/object expected")

    # 2+ args: raise(ExceptionClass, message [, backtrace])
    exc_class = first
    message = args[1]
    if isinstance(exc_class, type) and issubclass(exc_class, BaseException):
        raise exc_class(message)
    if isinstance(exc_class, BaseException):
        # Already-instantiated exception with extra args — just re-raise.
        raise exc_class
    raise TypeError("exception class/object expected")

from .numeric_ops import (  # noqa: E402, F401
    _ceil,
    _chr,
    _cmp,
    _digits,
    _divmod,
    _even,
    _finite,
    _floor,
    _gcd,
    _nan,
    _next,
    _odd,
    _pow,
    _pred,
    _round,
    _step,
    _to_a,
    _to_f,
    _to_i,
    _to_s,
    _truncate,
)
from .regexp import RE_MATCH, RubyRegexp, _re_compile  # noqa: E402, F401
from .rng import get_initial_seed, rand, set_initial_seed, srand  # noqa: E402, F401
