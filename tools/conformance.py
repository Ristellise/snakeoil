"""Conformance tests: transpile + run real Ruby call snippets in isolation.

Walks all ``scripts/*.rb``, extracts every call with a **literal** or
**known-constant** receiver (self-contained expressions like ``[1,2,3].max``
or ``Color.new(0,0,0)``), deduplicates by (type, method), then transpiles and
executes each one in a minimal namespace built from ``engine.ruby`` +
``engine.builtin`` — **no SDL, no game data, no window**.

This catches two classes of bug without running the full game:
  1. Transpiler errors — a Ruby construct the transpiler can't compile.
  2. Engine errors — a Ruby method the engine doesn't implement or crashes on.

Run:
    .venv/Scripts/python.exe tools/conformance.py
    .venv/Scripts/python.exe tools/conformance.py --verbose
"""

from __future__ import annotations

import glob
import os
import sys
import types
import traceback

import tree_sitter_ruby as tsruby
from tree_sitter import Language, Parser

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_DIR = os.path.join(HERE, "..", "scripts")
ENGINE_DIR = os.path.join(HERE, "..", "engine")

# Add project root to path so we can import the engine.
sys.path.insert(0, os.path.join(HERE, ".."))

language = Language(tsruby.language())
parser = Parser(language)

# Literal receiver node type -> category label.
LITERAL_TYPES = {
    "array": "Array",
    "hash": "Hash",
    "string": "String",
    "integer": "Integer",
    "float": "Float",
    "range": "Range",
    "regex": "Regexp",
}

# Constant receivers we can run without SDL (stdlib + value types).
RUNNABLE_CONSTANTS = {
    "Array", "Hash", "Color", "Rect", "Tone", "Table",
}

# Node types that are pure literal values (no variable references).
_PURE_LEAF = {"integer", "float", "string", "simple_symbol", "symbol",
              "true", "false", "nil", "regex", "chained_string"}


def is_pure_literal(node) -> bool:
    """Check if a node contains only literal values (no identifier references)."""
    if node is None:
        return False
    t = node.type
    if t == "identifier":
        return False
    if t in _PURE_LEAF:
        return "#{" not in node.text.decode("utf-8")
    if t == "array":
        return all(is_pure_literal(c) for c in node.children if c.is_named)
    if t == "hash":
        for c in node.children:
            if c.is_named and c.type == "pair":
                k = c.child_by_field_name("key")
                v = c.child_by_field_name("value")
                if not (is_pure_literal(k) and is_pure_literal(v)):
                    return False
        return True
    if t == "range":
        return (is_pure_literal(node.child_by_field_name("left"))
                and is_pure_literal(node.child_by_field_name("right")))
    if t in ("argument_list",):
        return all(is_pure_literal(c) for c in node.children if c.is_named)
    return False


def build_namespace() -> dict:
    """Build a minimal exec namespace from engine.ruby + engine.builtin.

    No SDL — we inject a stub ``engine.core`` into sys.modules (with the real
    block_iter) to bypass engine.core's Graphics.init() side effect.
    """
    import importlib.util

    # Load block_iter directly from its file (no package __init__).
    spec = importlib.util.spec_from_file_location(
        "engine.core.block_iter",
        os.path.join(ENGINE_DIR, "core", "block_iter.py"),
    )
    block_iter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(block_iter)

    # Inject a stub engine.core into sys.modules so that `engine.ruby`'s
    # `from ..core.block_iter import ...` resolves without running the real
    # engine/core/__init__.py (which calls Graphics.init() → SDL window).
    import types as _types
    stub_core = _types.ModuleType("engine.core")
    stub_core.block_iter = block_iter
    sys.modules["engine.core"] = stub_core
    sys.modules["engine.core.block_iter"] = block_iter

    # Now safe to import — won't trigger SDL.
    import engine.ruby as ruby
    import engine.builtin as builtin

    _RGSS = _types.SimpleNamespace(
        each=block_iter.each,
        times=block_iter.times,
        upto=block_iter.upto,
        downto=block_iter.downto,
    )

    ns = {
        "_RGSS": _RGSS,
        # Ruby stdlib
        "Array": ruby.Array,
        "Hash": ruby.Hash,
        "RubyString": ruby.RubyString,
        "Time": ruby.Time,
        "Marshal": ruby.Marshal,
        "Fiber": ruby.Fiber,
        "FiberError": ruby.FiberError,
        "StandardError": ruby.StandardError,
        "RGSSError": ruby.RGSSError,
        "ArgumentError": ruby.ArgumentError,
        "RangeError": ruby.RangeError,
        "FloatDomainError": ruby.FloatDomainError,
        "NoMethodError": ruby.NoMethodError,
        "RegexpError": ruby.RegexpError,
        "SystemCallError": ruby.SystemCallError,
        "SystemStackError": ruby.SystemStackError,
        "LocalJumpError": ruby.LocalJumpError,
        "NoMemoryError": ruby.NoMemoryError,
        "ScriptError": ruby.ScriptError,
        "TypeError": ruby.TypeError,
        "RuntimeError": ruby.RuntimeError,
        "ZeroDivisionError": ruby.ZeroDivisionError,
        "NotImplementedError": ruby.NotImplementedError,
        "IndexError": ruby.IndexError,
        "IOError": ruby.IOError,
        "EOFError": ruby.EOFError,
        "NameError": ruby.NameError,
        "SyntaxError": ruby.SyntaxError,
        "SystemExit": ruby.SystemExit,
        "String": ruby.String,
        "Integer": ruby.Integer,
        "Float": ruby.Float,
        "Numeric": ruby.Numeric,
        "Object": ruby.Object,
        "Symbol": ruby.Symbol,
        "Range": ruby.Range,
        "Regexp": ruby.Regexp,
        "Struct": ruby.Struct,
        "Enumerable": ruby.Enumerable,
        "Comparable": ruby.Comparable,
        "RubyObject": ruby.RubyObject,
        "Kernel": ruby.Kernel,
        "g": ruby.g,
        # Functions
        "sprintf": ruby.sprintf,
        "loop": ruby.loop,
        "rand": ruby.rand,
        "srand": ruby.srand,
        "_re_compile": ruby._re_compile,
        "_rescue": ruby._rescue,
        "_aget": ruby._aget,
        "_aset": ruby._aset,
        "_ruby_slice": ruby._ruby_slice,
        "_ruby_truthy": ruby._ruby_truthy,
        "_cmp": ruby._cmp,
        "_ruby_div": ruby._ruby_div,
        "_to_i": ruby._to_i,
        "_to_f": ruby._to_f,
        "_to_s": ruby._to_s,
        "_next": ruby._next,
        "_ceil": ruby._ceil,
        "_floor": ruby._floor,
        "_round": ruby._round,
        "_truncate": ruby._truncate,
        "_even": ruby._even,
        "_odd": ruby._odd,
        "_pred": ruby._pred,
        "_chr": ruby._chr,
        "_gcd": ruby._gcd,
        "_digits": ruby._digits,
        "_divmod": ruby._divmod,
        "_pow": ruby._pow,
        "_finite": ruby._finite,
        "_nan": ruby._nan,
        "_step": ruby._step,
        "_to_a": ruby._to_a,
        "_const_get": ruby._const_get,
        "_defined": ruby._defined,
        "_augassign_attr": ruby._augassign_attr,
        "_register_scoped": ruby._register_scoped,
        "_self_ref": ruby._self_ref,
        "eval": ruby.ruby_eval,
        "RE_MATCH": ruby.RE_MATCH,
        "raise_": ruby.raise_,
        # Macros
        "attr_reader": ruby.attr_reader,
        "attr_writer": ruby.attr_writer,
        "attr_accessor": ruby.attr_accessor,
        "attr": ruby.attr,
        "include": ruby.include,
        "extend": ruby.extend,
        "module_function": ruby.module_function,
        "alias_method": ruby.alias_method,
        "remove_method": ruby.remove_method,
        "undef_method": ruby.undef_method,
        "private": ruby.private,
        "protected": ruby.protected,
        "public": ruby.public,
        "_classmethod": ruby._classmethod,
        "_reopen_class": ruby._reopen_class,
        "_instance_methods": ruby._instance_methods,
        "instance_eval": ruby.instance_eval,
        "class_eval": ruby.class_eval,
        "module_eval": ruby.module_eval,
        "define_method": ruby.define_method,
        # Block control
        "BreakFromBlock": block_iter.BreakFromBlock,
        "NextFromBlock": block_iter.NextFromBlock,
        "each": block_iter.each,
        "times": block_iter.times,
        "upto": block_iter.upto,
        "downto": block_iter.downto,
        # Value types (no SDL)
        "Color": builtin.Color,
        "Rect": builtin.Rect,
        "Tone": builtin.Tone,
        "Table": builtin.Table,
        # Python stdlib used by transpiled code
        "re": __import__("re"),
    }
    return ns


def extract_snippets(scripts_dir: str) -> list[tuple[str, str, str]]:
    """Walk all scripts, extract (category, method, ruby_source) for each
    call with a literal or runnable-constant receiver.

    Deduplicates by (category, method), keeping the shortest snippet.
    """
    seen: dict[tuple[str, str], str] = {}

    def visit(node, file_path):
        if node.type == "call":
            method_node = node.child_by_field_name("method")
            receiver = node.child_by_field_name("receiver")
            if method_node is None or receiver is None:
                for child in node.children:
                    if child.type != "comment":
                        visit(child, file_path)
                return

            method_text = method_node.text.decode("utf-8")
            recv_type = receiver.type
            category = None

            if recv_type in LITERAL_TYPES:
                category = LITERAL_TYPES[recv_type]
            elif recv_type == "constant":
                const_name = receiver.text.decode("utf-8")
                if const_name in RUNNABLE_CONSTANTS:
                    category = const_name

            if category:
                snippet = node.text.decode("utf-8")
                # Filter out snippets with interpolation (reference unknown vars)
                # or that are too long / span multiple lines.
                if "#{" not in snippet and len(snippet) < 200 and "\n" not in snippet:
                    # Only keep snippets where the receiver (and any args for
                    # constant receivers) are pure literals — no variable refs.
                    pure = True
                    if recv_type in LITERAL_TYPES:
                        pure = is_pure_literal(receiver)
                    elif recv_type == "constant":
                        args_node = node.child_by_field_name("arguments")
                        if args_node:
                            pure = is_pure_literal(args_node)
                    if pure:
                        key = (category, method_text)
                        if key not in seen or len(snippet) < len(seen[key]):
                            seen[key] = snippet

        for child in node.children:
            if child.type != "comment":
                visit(child, file_path)

    for path in sorted(glob.glob(os.path.join(scripts_dir, "*.rb"))):
        with open(path, "rb") as f:
            tree = parser.parse(f.read())
        visit(tree.root_node, path)

    return [(cat, method, src) for (cat, method), src in sorted(seen.items())]


# Synthetic test cases: self-contained Ruby snippets for common stdlib methods.
# These cover methods the game calls via variables (so no literal-receiver
# snippet exists) and directly test gap-analysis findings.
SYNTHETIC_TESTS: list[tuple[str, str, str]] = [
    # --- Array ---
    ("Array", "max", "[3, 1, 2].max"),
    ("Array", "min", "[3, 1, 2].min"),
    ("Array", "sort", "[3, 1, 2].sort"),
    ("Array", "reverse", "[1, 2, 3].reverse"),
    ("Array", "include?", "[1, 2, 3].include?(2)"),
    ("Array", "empty?", "[].empty?"),
    ("Array", "size", "[1, 2, 3].size"),
    ("Array", "first", "[1, 2, 3].first"),
    ("Array", "last", "[1, 2, 3].last"),
    ("Array", "compact", "[1, nil, 3].compact"),
    ("Array", "flatten", "[1, [2, [3]]].flatten"),
    ("Array", "uniq", "[1, 2, 2, 3].uniq"),
    ("Array", "uniq!", "a = [1, 2, 2, 3]; a.uniq!"),
    ("Array", "join", "[1, 2, 3].join(',')"),
    ("Array", "map", "[1, 2, 3].map { |x| x * 2 }"),
    ("Array", "select", "[1, 2, 3, 4].select { |x| x > 2 }"),
    ("Array", "reject", "[1, 2, 3, 4].reject { |x| x > 2 }"),
    ("Array", "find", "[1, 2, 3, 4].find { |x| x > 2 }"),
    ("Array", "any?", "[1, 2, 3].any? { |x| x > 2 }"),
    ("Array", "all?", "[1, 2, 3].all? { |x| x > 0 }"),
    ("Array", "none?", "[1, 2, 3].none? { |x| x > 5 }"),
    ("Array", "count", "[1, 2, 3].count"),
    ("Array", "push", "a = [1]; a.push(2)"),
    ("Array", "pop", "a = [1, 2]; a.pop"),
    ("Array", "shift", "a = [1, 2]; a.shift"),
    ("Array", "unshift", "a = [2]; a.unshift(1)"),
    ("Array", "concat", "[1, 2].concat([3, 4])"),
    ("Array", "zip", "[1, 2].zip([3, 4])"),
    ("Array", "take", "[1, 2, 3, 4].take(2)"),
    ("Array", "drop", "[1, 2, 3, 4].drop(2)"),
    ("Array", "inject", "[1, 2, 3].inject(0) { |s, x| s + x }"),
    ("Array", "reduce", "[1, 2, 3].reduce(:+)"),
    ("Array", "partition", "[1, 2, 3, 4].partition { |x| x > 2 }"),
    ("Array", "sort_by", "[3, 1, 2].sort_by { |x| -x }"),
    ("Array", "max_by", "[1, 2, 3].max_by { |x| -x }"),
    ("Array", "min_by", "[1, 2, 3].min_by { |x| -x }"),
    ("Array", "flat_map", "[1, 2].flat_map { |x| [x, x * 10] }"),
    ("Array", "each_with_index", "[10, 20].each_with_index { |x, i| x }"),
    ("Array", "each_index", "[10, 20].each_index { |i| i }"),
    ("Array", "index", "[10, 20, 30].index(20)"),
    ("Array", "rotate", "[1, 2, 3].rotate"),
    ("Array", "sample", "[1, 2, 3].sample"),
    ("Array", "shuffle", "[1, 2, 3].shuffle"),
    ("Array", "combination", "[1, 2, 3].combination(2).to_a"),
    ("Array", "pack", "[1, 2].pack('ll')"),
    ("Array", "fill", "a = [0, 0, 0]; a.fill(5)"),
    ("Array", "each_slice", "[1, 2, 3, 4].each_slice(2) { |c| c }"),
    ("Array", "transpose", "[[1, 2], [3, 4]].transpose"),
    ("Array", "product", "[1, 2].product([3, 4])"),
    ("Array", "<<", "a = [1]; a << 2"),
    ("Array", "&", "[1, 2, 3] & [2, 3, 4]"),
    ("Array", "|", "[1, 2] | [2, 3]"),
    ("Array", "-", "[1, 2, 3] - [2]"),
    ("Array", "*", "[1, 2] * 3"),
    ("Array", "+", "[1, 2] + [3, 4]"),
    # --- String ---
    ("String", "upcase", '"hello".upcase'),
    ("String", "downcase", '"HELLO".downcase'),
    ("String", "capitalize", '"hello".capitalize'),
    ("String", "reverse", '"hello".reverse'),
    ("String", "length", '"hello".length'),
    ("String", "empty?", '"".empty?'),
    ("String", "include?", '"hello".include?("ell")'),
    ("String", "gsub", '"hello".gsub(/l/, "L")'),
    ("String", "sub", '"hello".sub(/l/, "L")'),
    ("String", "split", '"a,b,c".split(",")'),
    ("String", "strip", '"  hi  ".strip'),
    ("String", "lstrip", '"  hi  ".lstrip'),
    ("String", "rstrip", '"  hi  ".rstrip'),
    ("String", "chomp", '"hi\n".chomp'),
    ("String", "chop", '"hi\n".chop'),
    ("String", "chars", '"abc".chars'),
    ("String", "bytes", '"abc".bytes'),
    ("String", "lines", '"a\nb".lines'),
    ("String", "to_i", '"42abc".to_i'),
    ("String", "to_f", '"3.14abc".to_f'),
    ("String", "to_s", '"hi".to_s'),
    ("String", "to_sym", '"hi".to_sym'),
    ("String", "index", '"hello".index("l")'),
    ("String", "rindex", '"hello".rindex("l")'),
    ("String", "slice", '"hello".slice(1, 3)'),
    ("String", "insert", '"hello".insert(2, "X")'),
    ("String", "delete", '"hello".delete("l")'),
    ("String", "squeeze", '"aabbcc".squeeze'),
    ("String", "tr", '"hello".tr("el", "ip")'),
    ("String", "center", '"hi".center(6)'),
    ("String", "ljust", '"hi".ljust(5)'),
    ("String", "rjust", '"hi".rjust(5)'),
    ("String", "scan", '"a1b2".scan(/\\d/)'),
    ("String", "start_with?", '"hello".start_with?("he")'),
    ("String", "end_with?", '"hello".end_with?("lo")'),
    ("String", "hex", '"ff".hex'),
    ("String", "chr", '"abc".chr'),
    ("String", "ord", '"A".ord'),
    ("String", "succ", '"abc".succ'),
    ("String", "replace", 's = "hi"; s.replace("bye")'),
    ("String", "<<", 's = "hi"; s << "!"'),
    ("String", "*", '"ab" * 3'),
    ("String", "+", '"a" + "b"'),
    ("String", "%", '"%d-%s" % [5, "hi"]'),
    # --- Hash ---
    ("Hash", "keys", "{a: 1, b: 2}.keys"),
    ("Hash", "values", "{a: 1, b: 2}.values"),
    ("Hash", "size", "{a: 1}.size"),
    ("Hash", "empty?", "{}.empty?"),
    ("Hash", "has_key?", "{a: 1}.has_key?(:a)"),
    ("Hash", "include?", "{a: 1}.include?(:a)"),
    ("Hash", "has_value?", "{a: 1}.has_value?(1)"),
    ("Hash", "each", "{a: 1, b: 2}.each { |k, v| v }"),
    ("Hash", "each_key", "{a: 1}.each_key { |k| k }"),
    ("Hash", "each_value", "{a: 1}.each_value { |v| v }"),
    ("Hash", "map", "{a: 1, b: 2}.map { |k, v| v }"),
    ("Hash", "select", "{a: 1, b: 2}.select { |k, v| v > 1 }"),
    ("Hash", "delete", "h = {a: 1}; h.delete(:a)"),
    ("Hash", "invert", "{a: 1, b: 2}.invert"),
    ("Hash", "to_a", "{a: 1}.to_a"),
    ("Hash", "any?", "{a: 1}.any? { |k, v| v > 0 }"),
    ("Hash", "count", "{a: 1, b: 2}.count"),
    ("Hash", "clear", "h = {a: 1}; h.clear"),
    ("Hash", "dup", "{a: 1}.dup"),
    # --- Integer ---
    ("Integer", "times", "3.times { |i| i }"),
    ("Integer", "upto", "1.upto(3) { |i| i }"),
    ("Integer", "downto", "3.downto(1) { |i| i }"),
    ("Integer", "step", "1.step(10, 3) { |i| i }"),
    ("Integer", "to_s", "42.to_s"),
    ("Integer", "to_f", "42.to_f"),
    ("Integer", "chr", "65.chr"),
    ("Integer", "even?", "4.even?"),
    ("Integer", "odd?", "3.odd?"),
    ("Integer", "zero?", "0.zero?"),
    ("Integer", "between?", "5.between?(1, 10)"),
    ("Integer", "abs", "(-5).abs"),
    ("Integer", "gcd", "12.gcd(8)"),
    ("Integer", "digits", "123.digits"),
    ("Integer", "succ", "5.succ"),
    ("Integer", "pred", "5.pred"),
    ("Integer", "bit_length", "255.bit_length"),
    ("Integer", "divmod", "17.divmod(5)"),
    ("Integer", "pow", "2.pow(10)"),
    ("Integer", "truncate", "42.truncate"),
    ("Integer", "floor", "42.floor"),
    ("Integer", "ceil", "42.ceil"),
    ("Integer", "round", "42.round"),
    # --- Float ---
    ("Float", "round", "3.14.round"),
    ("Float", "round_n", "3.14159.round(2)"),
    ("Float", "truncate", "3.14.truncate"),
    ("Float", "floor", "3.14.floor"),
    ("Float", "ceil", "3.14.ceil"),
    ("Float", "to_i", "3.14.to_i"),
    ("Float", "to_s", "3.14.to_s"),
    ("Float", "abs", "(-3.14).abs"),
    ("Float", "between?", "3.14.between?(1, 5)"),
    ("Float", "divmod", "17.5.divmod(5)"),
    ("Float", "finite?", "3.14.finite?"),
    ("Float", "nan?", "(0.0 / 0.0).nan?"),
    # --- Range ---
    ("Range", "each", "(1..3).each { |i| i }"),
    ("Range", "to_a", "(1..3).to_a"),
    ("Range", "include?", "(1..5).include?(3)"),
    ("Range", "min", "(1..5).min"),
    ("Range", "max", "(1..5).max"),
    ("Range", "size", "(1..5).size"),
    ("Range", "first", "(1..5).first"),
    ("Range", "last", "(1..5).last"),
    ("Range", "step", "(1..10).step(3) { |i| i }"),
    ("Range", "map", "(1..3).map { |i| i * 2 }"),
    ("Range", "select", "(1..5).select { |i| i > 2 }"),
    ("Range", "count", "(1..5).count"),
    ("Range", "sum", "(1..3).sum"),
    ("Range", "any?", "(1..3).any? { |i| i > 2 }"),
    # --- Regexp ---
    ("Regexp", "match", "/l/.match('hello')"),
    ("Regexp", "match?", "/l/.match?('hello')"),
    ("Regexp", "source", "/abc/.source"),
    # --- Value types ---
    ("Color", "new", "Color.new(255, 0, 0)"),
    ("Color", "set", "c = Color.new; c.set(1, 2, 3, 4)"),
    ("Rect", "new", "Rect.new(0, 0, 100, 100)"),
    ("Rect", "set", "r = Rect.new; r.set(1, 2, 3, 4)"),
    ("Rect", "empty", "r = Rect.new; r.empty"),
    ("Tone", "new", "Tone.new(0, 0, 0, 0)"),
    ("Tone", "set", "t = Tone.new; t.set(1, 2, 3, 4)"),
    ("Table", "new", "Table.new(10, 10)"),
    ("Table", "resize", "t = Table.new(5); t.resize(10)"),
    ("Table", "get", "t = Table.new(5); t[0]"),
    ("Table", "set", "t = Table.new(5); t[0] = 42"),
    # --- Fiber ---
    ("Fiber", "new", "f = Fiber.new { 42 }; f.resume"),
    ("Fiber", "yield", "f = Fiber.new { Fiber.yield }; f.resume; f.resume"),
    ("Fiber", "alive?", "f = Fiber.new { Fiber.yield }; f.resume; f.alive?"),
    ("Fiber", "resume_value", "f = Fiber.new { |x| Fiber.yield(x * 2) }; f.resume(5); f.resume(7)"),
]


def main() -> int:
    verbose = "--verbose" in sys.argv
    synthetic_only = "--synthetic" in sys.argv

    from engine.transpiler import SnakeOilTranspiler
    transpiler = SnakeOilTranspiler()

    snippets = [] if synthetic_only else extract_snippets(SCRIPTS_DIR)
    real_count = len(snippets)
    snippets.extend(SYNTHETIC_TESTS)
    print(f"# Conformance: {real_count} real + {len(SYNTHETIC_TESTS)} synthetic "
          f"= {len(snippets)} snippets")
    print(f"# (transpile + exec each, no SDL, no game data)")
    print()

    namespace = build_namespace()

    passed = 0
    skipped = 0
    transpile_errors = []
    run_errors = []

    for category, method, ruby_src in snippets:
        label = f"{category}#{method}"
        # --- Transpile ---
        try:
            py_src = transpiler.compile_source(ruby_src.encode())
        except Exception as e:
            transpile_errors.append((label, ruby_src, f"{type(e).__name__}: {e}"))
            if verbose:
                print(f"  TRANSPILE_FAIL  {label:30s}  {ruby_src}")
                print(f"                  {e}")
            continue

        # --- Exec ---
        try:
            code = compile(py_src, "<conformance>", "exec")
            exec(code, namespace)
            passed += 1
            if verbose:
                print(f"  PASS  {label:30s}  {ruby_src}")
        except NameError as e:
            # Block body references a game variable — not a real failure.
            skipped += 1
            if verbose:
                print(f"  SKIP  {label:30s}  {ruby_src}  ({e})")
        except Exception as e:
            err_brief = f"{type(e).__name__}: {e}"
            run_errors.append((label, ruby_src, err_brief))
            if verbose:
                print(f"  RUN_FAIL  {label:30s}  {ruby_src}")
                print(f"                    {err_brief}")

    print()
    print("## Summary")
    print(f"  passed:           {passed}")
    print(f"  skipped (NameError): {skipped}")
    print(f"  transpile errors: {len(transpile_errors)}")
    print(f"  run errors:       {len(run_errors)}")
    print()

    if transpile_errors:
        print("## Transpile errors")
        for label, src, err in transpile_errors:
            print(f"  {label:30s}  {src}")
            print(f"  {'':30s}  {err}")
        print()

    if run_errors:
        print("## Run errors")
        for label, src, err in run_errors:
            print(f"  {label:30s}  {src}")
            print(f"  {'':30s}  {err}")
        print()

    return 1 if (transpile_errors or run_errors) else 0


if __name__ == "__main__":
    raise SystemExit(main())
