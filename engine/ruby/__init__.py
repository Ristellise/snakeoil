"""Pure Ruby standard library reimplementation.

Ruby builtin types (Hash, Array, RubyString) reimplemented as Python subclasses,
plus Kernel helpers, metaprogramming constructs, and module/attribute macros.
Nothing here is RGSS-specific — this is the reusable Ruby language layer."""

from ._globals import g, GlobalVars
from .hash import Hash
from .array import Array, _invoke_block
from .string import RubyString
from .functions import RE_MATCH, sprintf, loop, each, _rescue, _aset, _augassign_attr, _register_scoped, _self_ref, rand, srand, _ruby_truthy, _const_get
from .macros import (
    attr_reader,
    attr_writer,
    attr_accessor,
    attr,
    _instance_methods,
    include,
    extend,
    module_function,
    alias_method,
    remove_method,
    undef_method,
    private,
    protected,
    public,
)
from .metaprogramming import (
    _classmethod,
    _reopen_class,
    Enumerable,
    Comparable,
    Kernel,
    Singleton,
    RubyObject,
    Struct,
    instance_eval,
    class_eval,
    module_eval,
    define_method,
)

__all__ = [
    "g",
    "GlobalVars",
    "Hash",
    "Array",
    "RubyString",
    "_invoke_block",
    "RE_MATCH",
    "sprintf",
    "loop",
    "each",
    "_rescue",
    "_aset",
    "_ruby_truthy",
    "_const_get",
    "_augassign_attr",
    "_register_scoped",
    "_self_ref",
    "attr_reader",
    "attr_writer",
    "attr_accessor",
    "attr",
    "_instance_methods",
    "include",
    "extend",
    "module_function",
    "alias_method",
    "remove_method",
    "undef_method",
    "private",
    "protected",
    "public",
    "_classmethod",
    "_reopen_class",
    "Enumerable",
    "Comparable",
    "Kernel",
    "Singleton",
    "RubyObject",
    "Struct",
    "instance_eval",
    "class_eval",
    "module_eval",
    "define_method",
]
