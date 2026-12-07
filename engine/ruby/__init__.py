"""Pure Ruby standard library reimplementation.

Ruby builtin types (Hash, Array, RubyString) reimplemented as Python subclasses,
plus Kernel helpers, metaprogramming constructs, and module/attribute macros.
Nothing here is RGSS-specific — this is the reusable Ruby language layer."""

# Ruby built-in class aliases. Scripts reference these by name (e.g.
# ``isinstance(diagram, String)``) and reopen them (``class String``).
# They must point to the real Python type so ``is_a?`` / ``instance_of?``
# checks work and ``_reopen_class`` copies methods onto the right class.
import numbers as _numbers
import re as _re

from ._globals import GlobalVars, g
from .array import Array, _invoke_block
from .exceptions import (
    ArgumentError,
    EOFError,
    Errno,
    FloatDomainError,
    IndexError,
    IOError,
    LocalJumpError,
    NameError,
    NoMemoryError,
    NoMethodError,
    NotImplementedError,
    RangeError,
    RegexpError,
    RGSSError,
    RGSSReset,
    RuntimeError,
    ScriptError,
    StandardError,
    SyntaxError,
    SystemCallError,
    SystemExit,
    SystemStackError,
    TypeError,
    ZeroDivisionError,
)
from .hash import Hash
from .marshal import Marshal
from .rb_fiber import Fiber, FiberError
from .rb_gc import GC
from .rb_math import Math
from .rb_time import Time
from .rb_zlib import Zlib
from .string import RubyString

String = RubyString
Integer = int
Float = float
Numeric = _numbers.Number  # common base of int & float for is_a?(Numeric)
Object = None  # set below, after RubyObject is imported
# NilClass/TrueClass/FalseClass: Python's NoneType/bool can't be subclassed,
# so we use RubyObject as a placeholder. Scripts reopen them to add methods
# but never check is_a?(NilClass) etc.
NilClass = None  # set below, after RubyObject is imported
TrueClass = None  # set below, after RubyObject is imported
FalseClass = None  # set below, after RubyObject is imported
Symbol = str  # symbols are strings in our implementation
Proc = object  # placeholder — blocks are plain Python callables
Range = range
from .functions import (
    RE_MATCH,
    TOPLEVEL_BINDING,
    RubyRegexp,
    _aget,
    _aset,
    _augassign_attr,
    _break_block,
    _ceil,
    _chr,
    _cmp,
    _const_get,
    _defined,
    _digits,
    _divmod,
    _even,
    _finite,
    _floor,
    _gcd,
    _nan,
    _next,
    _next_block,
    _odd,
    _pow,
    _pred,
    _re_compile,
    _register_scoped,
    _rescue,
    _round,
    _ruby_div,
    _ruby_slice,
    _ruby_truthy,
    _self_ref,
    _step,
    _to_a,
    _to_f,
    _to_i,
    _to_s,
    _truncate,
    caller,
    each,
    loop,
    p,
    proc,
    puts,
    raise_,
    rand,
    ruby_eval,
    sprintf,
    srand,
)

Regexp = RubyRegexp
from .macros import (
    _instance_methods,
    alias_method,
    attr,
    attr_accessor,
    attr_reader,
    attr_writer,
    extend,
    include,
    module_function,
    private,
    private_class_method,
    protected,
    public,
    public_class_method,
    remove_method,
    undef_method,
)
from .metaprogramming import (
    Comparable,
    Enumerable,
    Kernel,
    RubyObject,
    Singleton,
    Struct,
    _classmethod,
    _DeferredSelfNew,
    _reopen_class,
    _RubyMethod,
    class_eval,
    define_method,
    instance_eval,
    module_eval,
)

# Now that RubyObject is imported, wire up Object and Proc aliases
Object = RubyObject
NilClass = RubyObject
TrueClass = RubyObject
FalseClass = RubyObject
Proc = _RubyMethod

# Standard Ruby 1.9 / RGSS3 platform constants
RUBY_PLATFORM = RubyString("i386-mingw32")
RUBY_VERSION = RubyString("1.9.2")
RUBY_ENGINE = RubyString("ruby")
RUBY_RELEASE_DATE = RubyString("2011-07-09")
RUBY_PATCHLEVEL = 290

__all__ = [
    "g",
    "GlobalVars",
    "Hash",
    "Array",
    "RubyString",
    "Time",
    "Marshal",
    "Math",
    "GC",
    "Zlib",
    "Fiber",
    "FiberError",
    "StandardError",
    "RGSSError",
    "RGSSReset",
    "ArgumentError",
    "RangeError",
    "FloatDomainError",
    "NoMethodError",
    "RegexpError",
    "SystemCallError",
    "SystemStackError",
    "LocalJumpError",
    "NoMemoryError",
    "ScriptError",
    "TypeError",
    "RuntimeError",
    "ZeroDivisionError",
    "NotImplementedError",
    "IndexError",
    "IOError",
    "EOFError",
    "NameError",
    "SyntaxError",
    "SystemExit",
    "_invoke_block",
    "RE_MATCH",
    "sprintf",
    "loop",
    "each",
    "_rescue",
    "_aget",
    "_aset",
    "_ruby_slice",
    "_ruby_truthy",
    "_cmp",
    "_ruby_div",
    "_to_i",
    "_to_f",
    "_to_s",
    "_next",
    "_ceil",
    "_floor",
    "_round",
    "_truncate",
    "_const_get",
    "_defined",
    "_re_compile",
    "ruby_eval",
    "raise_",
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
    "private_class_method",
    "protected",
    "public",
    "public_class_method",
    "_classmethod",
    "_DeferredSelfNew",
    "_reopen_class",
    "RUBY_PLATFORM",
    "RUBY_VERSION",
    "RUBY_ENGINE",
    "RUBY_RELEASE_DATE",
    "RUBY_PATCHLEVEL",
    "Enumerable",
    "Comparable",
    "Kernel",
    "Singleton",
    "RubyObject",
    "String",
    "Integer",
    "Float",
    "Numeric",
    "Object",
    "NilClass",
    "TrueClass",
    "FalseClass",
    "Symbol",
    "Proc",
    "Range",
    "Regexp",
    "Struct",
    "instance_eval",
    "class_eval",
    "module_eval",
    "define_method",
]
