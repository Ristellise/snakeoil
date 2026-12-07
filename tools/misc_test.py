"""Isolated regression tests for specific engine/transpiler bugs.

Each test reproduces a concrete failure found in the wild (usually via
``py-spy`` on a frozen ``main.py``) as a minimal, self-contained Ruby
snippet. A test transpiles the snippet, checks the output, and executes it
under a timeout so a hang fails the test instead of hanging the suite.

Run:
    .venv/Scripts/python.exe tools/misc_test.py
    .venv/Scripts/python.exe tools/misc_test.py -v
"""

from __future__ import annotations

import os
import sys
import threading
import unittest
from typing import Any

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))

import engine.ruby as ruby
from engine.transpiler import SnakeOilTranspiler


def transpile(src: str) -> str:
    """Transpile a Ruby source string to Python source."""
    return SnakeOilTranspiler().compile_source(src.encode())


def exec_namespace() -> dict:
    """Minimal namespace for executing transpiled snippets (no SDL/game)."""
    import types as _types

    from engine.core import block_iter

    _RGSS = _types.SimpleNamespace(
        each=block_iter.each,
        times=block_iter.times,
        upto=block_iter.upto,
        downto=block_iter.downto,
    )
    return {
        "_RGSS": _RGSS,
        "RubyString": ruby.RubyString,
        "Array": ruby.Array,
        "Hash": ruby.Hash,
        "String": ruby.String,
        "Integer": ruby.Integer,
        "Float": ruby.Float,
        "Numeric": ruby.Numeric,
        "RubyObject": ruby.RubyObject,
        "Object": ruby.Object,
        "NilClass": ruby.NilClass,
        "Proc": ruby.Proc,
        "Range": ruby.Range,
        "Regexp": ruby.Regexp,
        "Struct": ruby.Struct,
        "Time": ruby.Time,
        "Zlib": ruby.Zlib,
        "StandardError": ruby.StandardError,
        "RGSSError": ruby.RGSSError,
        "RGSSReset": ruby.RGSSReset,
        "raise_": ruby.raise_,
        "g": ruby.g,
        "rand": ruby.rand,
        "srand": ruby.srand,
        "loop": ruby.loop,
        "each": block_iter.each,
        "times": block_iter.times,
        "upto": block_iter.upto,
        "downto": block_iter.downto,
        "BreakFromBlock": block_iter.BreakFromBlock,
        "NextFromBlock": block_iter.NextFromBlock,
        "ReturnFromBlock": block_iter.ReturnFromBlock,
        "_next_block": ruby._next_block,
        "_break_block": ruby._break_block,
        "_rescue": ruby._rescue,
        "_aget": ruby._aget,
        "_aset": ruby._aset,
        "_ruby_slice": ruby._ruby_slice,
        "_augassign_attr": ruby._augassign_attr,
        "_register_scoped": ruby._register_scoped,
        "_self_ref": ruby._self_ref,
        "_classmethod": ruby._classmethod,
        "_reopen_class": ruby._reopen_class,
        "Enumerable": ruby.Enumerable,
        "Comparable": ruby.Comparable,
        "attr": ruby.attr,
        "attr_reader": ruby.attr_reader,
        "attr_writer": ruby.attr_writer,
        "attr_accessor": ruby.attr_accessor,
        "include": ruby.include,
        "extend": ruby.extend,
        "instance_eval": ruby.instance_eval,
        "class_eval": ruby.class_eval,
        "module_eval": ruby.module_eval,
        "RE_MATCH": ruby.RE_MATCH,
        "_ruby_truthy": ruby._ruby_truthy,
        "_re_compile": ruby._re_compile,
        "_cmp": ruby._cmp,
        "_ruby_div": ruby._ruby_div,
        "_to_i": ruby._to_i,
        "_to_f": ruby._to_f,
        "_to_s": ruby._to_s,
        "_to_a": ruby._to_a,
        "_next": ruby._next,
        "_pred": ruby._pred,
        "_ceil": ruby._ceil,
        "_floor": ruby._floor,
        "_round": ruby._round,
        "_truncate": ruby._truncate,
        "_even": ruby._even,
        "_odd": ruby._odd,
        "_chr": ruby._chr,
        "_gcd": ruby._gcd,
        "_digits": ruby._digits,
        "_divmod": ruby._divmod,
        "_pow": ruby._pow,
        "_finite": ruby._finite,
        "_nan": ruby._nan,
        "_step": ruby._step,
        "_const_get": ruby._const_get,
        "__name__": "misc_test",
    }


class BeginUntilWithCaseBody(unittest.TestCase):
    """``begin ... case ... end until cond`` must keep its body.

    Root cause of a hard freeze in ``scripts/234_カルト鳥籠_イベント範囲.rb``
    ``CaltRangeEvent.read_diagram`` (found via ``py-spy dump``): the loop

        begin
          case diagram.slice!(0, 1)
          when "\\n" then ...
          ...
          end
        end until diagram.empty?

    transpiled to an empty body::

        while not _ruby_truthy(diagram.empty_is()):
            pass

    because ``visit_until_modifier`` only kept the body when it was a single
    statement. A ``case`` transpiles to *two* statements (``_case_0 = recv``
    plus the ``if/elif`` chain), so the multi-statement list was dropped and
    replaced with ``pass``. With the body gone, ``diagram`` never shrinks and
    the loop spins forever.

    The same bug affects ``visit_while_modifier`` (``begin ... end while``).
    """

    SNIPPET = (
        'diagram = "abc"\n'
        "range_list = []\n"
        "begin\n"
        "  case diagram.slice!(0, 1)\n"
        '  when "a"\n'
        "    range_list.push [1]\n"
        '  when "b"\n'
        "    range_list.push [2]\n"
        "  end\n"
        "end until diagram.empty?\n"
    )

    def test_body_not_dropped_to_pass(self) -> None:
        """The transpiled loop body must contain the case logic, not ``pass``."""
        out = transpile(self.SNIPPET)
        # The while loop must have a real body — the case dispatch. If the
        # body was dropped, the loop is `while ...: pass` (infinite loop).
        self.assertIn("while", out)
        # `range_list.push` (→ range_list.push(...)) must appear INSIDE the
        # loop body. If it's absent, the body was dropped to `pass`.
        self.assertIn(
            "range_list.push",
            out,
            msg="loop body was dropped to `pass` — case statement lost:\n"
            + out,
        )

    def test_loop_terminates(self) -> None:
        """Executing the snippet must terminate (not hang forever).

        Runs the transpiled code in a thread with a hard timeout. If the body
        was dropped, ``diagram`` never empties and this hangs — the test
        fails instead of hanging the suite.
        """
        out = transpile(self.SNIPPET)
        ns = exec_namespace()

        result: dict = {}

        def run() -> None:
            try:
                exec(out, ns)
                result["ok"] = True
            except BaseException as exc:  # noqa: BLE001
                result["exc"] = exc

        t = threading.Thread(target=run, daemon=True)
        t.start()
        t.join(timeout=5.0)
        if t.is_alive():
            self.fail(
                "loop did not terminate within 5s — body was dropped to "
                "`pass`, so `diagram` never empties (infinite loop):\n" + out
            )
        if "exc" in result:
            raise result["exc"]
        # After the loop, every char was sliced off → diagram is empty.
        self.assertEqual(str(ns["diagram"]), "")


class SpaceshipOperator(unittest.TestCase):
    """``a <=> b`` (spaceship) must transpile to ``_cmp(a, b)``, not ``a + b``.

    Root cause: the transpiler's binary-operator dispatch in
    ``_expressions.py`` looked up the operator in ``op_map`` with a fallback
    of ``ast.Add``. ``<=>`` was not in the map, so ``a <=> b`` silently
    became ``a + b`` — a wrong-value bug (not a crash). Used in 2 scripts
    (207, 216) inside ``sort!`` blocks; latent because ``Array#sort!`` is
    not yet implemented, but would corrupt sort order once it lands.

    Ruby ``<=>`` returns -1 / 0 / 1, or ``nil`` if the operands are
    incomparable (e.g. ``1 <=> "a"``, or NaN). Python raises ``TypeError``
    for incomparable operands, so a helper is needed to return ``None``.
    """

    def test_transpiles_to_cmp_not_add(self) -> None:
        """``a <=> b`` must emit ``_cmp(a, b)``, never ``a + b``."""
        out = transpile("x = a <=> b\n")
        self.assertIn("_cmp(a, b)", out)
        self.assertNotIn("a + b", out)

    def test_cmp_helper_values(self) -> None:
        """``_cmp`` returns -1 / 0 / 1, or None for incomparable operands."""
        self.assertEqual(ruby._cmp(1, 2), -1)
        self.assertEqual(ruby._cmp(2, 2), 0)
        self.assertEqual(ruby._cmp(3, 2), 1)
        # incomparable (int vs str) → None, not TypeError
        self.assertIsNone(ruby._cmp(1, "a"))
        # NaN → None (NaN is not <, >, or == any number)
        self.assertIsNone(ruby._cmp(float("nan"), 1.0))

    def test_executes_correctly(self) -> None:
        """Transpiled ``<=>`` must produce correct results at runtime."""
        out = transpile(
            "lo = 1 <=> 2\n"
            "eq = 5 <=> 5\n"
            "hi = 9 <=> 3\n"
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertEqual(ns["lo"], -1)
        self.assertEqual(ns["eq"], 0)
        self.assertEqual(ns["hi"], 1)


class ToSPreservesRubyString(unittest.TestCase):
    """``_to_s(numeric)`` must return a ``RubyString``, not a plain ``str``.

    Root cause of the flaky ``TypeError: must be str or None, not re.Pattern``
    crash (todo #01), reproduced deterministically via TAS at the title/save
    screen in ``302_MOG_Monogatari`` ``draw_picture_number_file``::

        number = value.abs.to_s.split(//)   # // → _re_compile('')

    ``_to_s`` dispatched ``recv.to_s`` when present, else fell back to
    ``str(recv)``. Plain numerics (``int``/``float``) have no ``to_s``, so
    ``_to_s(abs(123))`` returned a plain ``str``. The subsequent
    ``.split(_re_compile(''))`` then called Python's ``str.split``, which
    rejects ``re.Pattern`` — instead of ``RubyString.split``, which handles
    regex patterns. This broke every ``.to_s.<ruby_str_method>`` chain on a
    numeric ``to_s`` result (34 sites across scripts), not just ``split``.
    """

    def test_to_s_on_int_returns_rubystring(self) -> None:
        """``_to_s(int)`` must return a ``RubyString`` so methods chain."""
        result = ruby._to_s(abs(123))
        self.assertIsInstance(result, ruby.RubyString)
        self.assertEqual(str(result), "123")

    def test_split_on_numeric_to_s_with_regex(self) -> None:
        """The exact crash repro: ``value.abs.to_s.split(//)`` must work.

        ``//`` transpiles to ``_re_compile('')`` (a compiled ``re.Pattern``).
        ``RubyString.split`` handles ``re.Pattern``; plain ``str.split`` does
        not — so ``_to_s`` must preserve the ``RubyString`` type.
        """
        s = ruby._to_s(abs(123))
        parts = s.split(ruby._re_compile(""))
        self.assertEqual([str(p) for p in parts], ["1", "2", "3"])

    def test_transpiled_chain_executes(self) -> None:
        """Transpiled ``value.abs.to_s.split(//)`` runs without TypeError."""
        out = transpile("number = 123.abs.to_s.split(//)\n")
        ns = exec_namespace()
        exec(out, ns)
        self.assertEqual([str(p) for p in ns["number"]], ["1", "2", "3"])


class StringEscapesAndChainedStrings(unittest.TestCase):
    """Double-quoted escapes, octal UTF-8 sequences, single-quoted literals, and chained strings."""

    def test_double_quoted_escapes(self) -> None:
        out = transpile(
            'nl = "a\\nb"\n'
            'esc = "\\eV[1]"\n'
            'nul = "\\x00" * 4\n'
            'vu = "\\343\\202\\224"\n'
            'sq = \'\\n\\e\'\n'
            'ch = "foo" "bar"\n'
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertEqual(str(ns["nl"]), "a\nb")
        self.assertEqual(str(ns["esc"]), "\x1bV[1]")
        self.assertEqual(len(ns["nul"]), 4)
        self.assertEqual(str(ns["nul"]), "\x00\x00\x00\x00")
        self.assertEqual(str(ns["vu"]), "ゔ")
        self.assertEqual(str(ns["sq"]), r"\n\e")
        self.assertEqual(str(ns["ch"]), "foobar")


class RegexAndMatchSemantics(unittest.TestCase):
    """Regex escapes, flags, =~ operand order, and $1..$N capture groups."""

    def test_regex_escapes_and_flags(self) -> None:
        out = transpile(
            's = "\\eV[42]"\n'
            's.gsub!(/\\ev\\[(\\d+)\\]/i) { $1.to_i + 8 }\n'
            'empty_note = ""\n'
            'm1 = empty_note =~ /<tag:(\\d+)>/\n'
            'm2 = "<tag:7>" =~ /<tag:(\\d+)>/\n'
            'g1 = $1\n'
            'm3 = /<tag:(\\d+)>/ =~ "<tag:9>"\n'
            'g2 = $1\n'
            'nil_match = /abc/.match(nil)\n'
            'sub_cap = "item_15"[/(\\d+)/, 1]\n'
            'slc = "hello\nworld".slice(/^.*$/) \n'
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertEqual(str(ns["s"]), "50")
        self.assertIsNone(ns["m1"])
        self.assertEqual(ns["m2"], 0)
        self.assertEqual(str(ns["g1"]), "7")
        self.assertEqual(ns["m3"], 0)
        self.assertEqual(str(ns["g2"]), "9")
        self.assertIsNone(ns["nil_match"])
        self.assertEqual(str(ns["sub_cap"]), "15")
        self.assertEqual(str(ns["slc"]), "hello")


class StatementExpressionsAndImplicitReturns(unittest.TestCase):
    """Statement-level literals/unaries, implicit return of assignments and subscript ||=."""

    def test_implicit_returns(self) -> None:
        out = transpile(
            "class Box\n"
            "  def initialize\n"
            "    @data = []\n"
            "    @cache = {}\n"
            "  end\n"
            "  def false_val; false; end\n"
            "  def not_empty; ![1].empty?; end\n"
            "  def [](i)\n"
            "    @data[i] ||= i * 10\n"
            "  end\n"
            "  def join_lines(arr)\n"
            '    arr.inject("") { |r, t| r += t + "\\n" }\n'
            "  end\n"
            "  def put(k, v)\n"
            "    return true, (@cache[k] = v)\n"
            "  end\n"
            "end\n"
            "b = Box.new\n"
            "f_res = b.false_val\n"
            "ne_res = b.not_empty\n"
            "idx_res = b[3]\n"
            'inj_res = b.join_lines(["a", "b"])\n'
            'ok, val = b.put("x", 99)\n'
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertIs(ns["f_res"], False)
        self.assertIs(ns["ne_res"], True)
        self.assertEqual(ns["idx_res"], 30)
        self.assertEqual(str(ns["inj_res"]), "a\nb\n")
        self.assertIs(ns["ok"], True)
        self.assertEqual(ns["val"], 99)


class BlockExpressionsAndControlFlow(unittest.TestCase):
    """Blocks in expression position and next/break/return inside blocks."""

    def test_blocks_in_expressions_and_control_flow(self) -> None:
        out = transpile(
            "class Finder\n"
            "  def first_over(arr, limit)\n"
            "    arr.each do |x|\n"
            "      return x * 10 if x > limit\n"
            "    end\n"
            "    return -1\n"
            "  end\n"
            "end\n"
            "f = [1, 4, 2].find { |x| x > 2 }\n"
            "s = [1, 2, 3, 4].select do |x|\n"
            "  y = x * 2\n"
            "  next y > 4\n"
            "end\n"
            "comb = [1, 2].collect { |x| x + 1 } + [10]\n"
            "ret_val = Finder.new.first_over([1, 5, 9], 3)\n"
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertEqual(ns["f"], 4)
        self.assertEqual(list(ns["s"]), [3, 4])
        self.assertEqual(list(ns["comb"]), [2, 3, 10])
        self.assertEqual(ns["ret_val"], 50)


class ControlFlowAndParameters(unittest.TestCase):
    """Parameter-referencing defaults, case/when constants, unless/else, bare Kernel calls."""

    def test_params_case_unless_and_bare_rand(self) -> None:
        out = transpile(
            "class Mover\n"
            "  ROUTE_END = 0\n"
            "  MODE = 2\n"
            "  case MODE\n"
            "  when 2\n"
            "    TABLE = [10, 20]\n"
            "  end\n"
            "  def pair(ax, ay = ax)\n"
            "    [ax, ay]\n"
            "  end\n"
            "  def check_case(v)\n"
            "    case v\n"
            "    when ROUTE_END\n"
            '      "end"\n'
            "    when /^ok/\n"
            '      "regex"\n'
            "    when String\n"
            '      "str"\n'
            "    when 1..3\n"
            '      "range"\n'
            "    else\n"
            '      "other"\n'
            "    end\n"
            "  end\n"
            "  def check_unless(flag)\n"
            "    unless flag\n"
            '      "was_false"\n'
            "    else\n"
            '      "was_true"\n'
            "    end\n"
            "  end\n"
            "  def tbl; TABLE[1]; end\n"
            "end\n"
            "m = Mover.new\n"
            "p1 = m.pair(7)\n"
            "p2 = m.pair(7, 9)\n"
            "c0 = m.check_case(0)\n"
            'cs = m.check_case("hi")\n'
            "cr = m.check_case(2)\n"
            'cx = m.check_case("ok_go")\n'
            "u0 = m.check_unless(false)\n"
            "u1 = m.check_unless(true)\n"
            "tb = m.tbl\n"
            "r_ok = rand < 2.0\n"
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertEqual(list(ns["p1"]), [7, 7])
        self.assertEqual(list(ns["p2"]), [7, 9])
        self.assertEqual(str(ns["c0"]), "end")
        self.assertEqual(str(ns["cs"]), "str")
        self.assertEqual(str(ns["cr"]), "range")
        self.assertEqual(str(ns["cx"]), "regex")
        self.assertEqual(str(ns["u0"]), "was_false")
        self.assertEqual(str(ns["u1"]), "was_true")
        self.assertEqual(ns["tb"], 20)
        self.assertIs(ns["r_ok"], True)


class ClassMetaprogrammingAndAttributes(unittest.TestCase):
    """Coexisting instance/class methods, @@cvar writes, nested module reopens, attr_writer vs set_."""

    def test_metaprogramming_edge_cases(self) -> None:
        out = transpile(
            "module Outer\n"
            "  module Inner\n"
            "    A = 1\n"
            "  end\n"
            "end\n"
            "module Outer\n"
            "  module Inner\n"
            "    B = 2\n"
            "  end\n"
            "end\n"
            "class SceneSample\n"
            "  @@start = false\n"
            "  attr_reader :items, :direction\n"
            "  def initialize\n"
            "    @items = []\n"
            "    @direction = 2\n"
            "  end\n"
            "  def set_direction(d)\n"
            "    @direction = d if d != 0\n"
            "  end\n"
            "  def start\n"
            "    @@start = false\n"
            '    "instance_started"\n'
            "  end\n"
            "  def self.start\n"
            "    @@start = true\n"
            "  end\n"
            "  def self.start?\n"
            "    @@start\n"
            "  end\n"
            "end\n"
            "class SceneSample\n"
            "  attr_writer :direction\n"
            "end\n"
            "SceneSample.start\n"
            "before_inst = SceneSample.start?\n"
            "inst = SceneSample.new\n"
            "inst_ret = inst.start\n"
            "after_inst = SceneSample.start?\n"
            "inst.items.push(42)\n"
            "inst.set_direction(0)\n"
            "dir_after_zero = inst.direction\n"
            "inst.direction = 8\n"
            "dir_after_assign = inst.direction\n"
            "sum_ab = Outer::Inner::A + Outer::Inner::B\n"
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertIs(ns["before_inst"], True)
        self.assertEqual(str(ns["inst_ret"]), "instance_started")
        self.assertIs(ns["after_inst"], False)
        self.assertEqual(list(ns["inst"].items()), [42])
        self.assertEqual(ns["dir_after_zero"], 2)
        self.assertEqual(ns["dir_after_assign"], 8)
        self.assertEqual(ns["sum_ab"], 3)


class OrAssignRubyTruthiness(unittest.TestCase):
    """``||=`` and ``&&=`` must use Ruby truthiness (0, "", [], {} are truthy)."""

    def test_or_assign_preserves_zero_and_empty_containers(self) -> None:
        out = transpile(
            "a = 0\n"
            "a ||= 99\n"
            's = ""\n'
            's ||= "fallback"\n'
            "arr = []\n"
            "orig_arr = arr\n"
            "arr ||= [1, 2]\n"
            "same_arr = arr.equal?(orig_arr)\n"
            "n = nil\n"
            "n ||= 42\n"
            "f = false\n"
            "f ||= 77\n"
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertEqual(ns["a"], 0)
        self.assertEqual(str(ns["s"]), "")
        self.assertIs(ns["same_arr"], True)
        self.assertEqual(ns["n"], 42)
        self.assertEqual(ns["f"], 77)


class NumericAndRangeEdgeCases(unittest.TestCase):
    """Numeric and Range methods routed via Option A."""

    def test_numeric_and_range_methods(self) -> None:
        out = transpile(
            "ev = 4.even?\n"
            "od = 3.odd?\n"
            "ch = 65.chr\n"
            "gc = 12.gcd(8)\n"
            "dg = 123.digits\n"
            "dm = 17.divmod(5)\n"
            "pw = 2.pow(10)\n"
            "st = []\n"
            "1.step(7, 3) { |i| st << i }\n"
            "ra = (1..4).to_a\n"
            "rmin = (2..6).min\n"
            "rmax = (2..6).max\n"
            "rsum = (1..4).sum\n"
            "rcnt = (1..5).count\n"
            "rinc = (1..5).include?(3)\n"
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertIs(ns["ev"], True)
        self.assertIs(ns["od"], True)
        self.assertEqual(str(ns["ch"]), "A")
        self.assertEqual(ns["gc"], 4)
        self.assertEqual(list(ns["dg"]), [3, 2, 1])
        self.assertEqual(list(ns["dm"]), [3, 2])
        self.assertEqual(ns["pw"], 1024)
        self.assertEqual(list(ns["st"]), [1, 4, 7])
        self.assertEqual(list(ns["ra"]), [1, 2, 3, 4])
        self.assertEqual(ns["rmin"], 2)
        self.assertEqual(ns["rmax"], 6)
        self.assertEqual(ns["rsum"], 10)
        self.assertEqual(ns["rcnt"], 5)
        self.assertIs(ns["rinc"], True)


class EnumerableAndComparableMixins(unittest.TestCase):
    """Custom classes including Enumerable and Comparable."""

    def test_enumerable_and_comparable(self) -> None:
        out = transpile(
            "class Bag\n"
            "  include Enumerable\n"
            "  def initialize(items)\n"
            "    @items = items\n"
            "  end\n"
            "  def each(&block)\n"
            "    @items.each(&block)\n"
            "  end\n"
            "end\n"
            "class Card\n"
            "  include Comparable\n"
            "  attr(:rank, true)\n"
            "  def initialize(rank)\n"
            "    @rank = rank\n"
            "  end\n"
            "  def <=>(other)\n"
            "    @rank <=> other.rank\n"
            "  end\n"
            "end\n"
            "b = Bag.new([3, 1, 4, 2])\n"
            "mapped = b.map { |x| x * 2 }\n"
            "evens = b.select { |x| x.even? }\n"
            "total = b.inject(0) { |acc, x| acc + x }\n"
            "c1 = Card.new(5)\n"
            "c2 = Card.new(10)\n"
            "lt = c1 < c2\n"
            "btw = c1.between?(Card.new(1), Card.new(7))\n"
            "sorted_ranks = [c2, c1].sort.map { |c| c.rank }\n"
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertEqual(list(ns["mapped"]), [6, 2, 8, 4])
        self.assertEqual(list(ns["evens"]), [4, 2])
        self.assertEqual(ns["total"], 10)
        self.assertIs(ns["lt"], True)
        self.assertIs(ns["btw"], True)
        self.assertEqual(list(ns["sorted_ranks"]), [5, 10])


class RpgPhase2AndFileIO(unittest.TestCase):
    """Phase 2 RPG::* classes, File.open block IO, and instance_eval."""

    def test_rpg_phase2_file_open_and_instance_eval(self) -> None:
        import os
        import tempfile

        from engine.rgss import RPG, File
        from engine.rgss import rpg as _rpg_data
        from engine.ruby import Marshal

        with tempfile.TemporaryDirectory() as tmpdir:
            save_path = os.path.join(tmpdir, "test_save.rvdata2")
            out = transpile(
                "ce = RPG::CommonEvent.new\n"
                "ce.trigger = 2\n"
                "is_par = ce.parallel?\n"
                "is_auto = ce.autorun?\n"
                "en = RPG::Enemy.new\n"
                "is_base = en.is_a?(RPG::BaseItem)\n"
                "an = RPG::Animation.new\n"
                "an.position = 3\n"
                "to_scr = an.to_screen?\n"
                "class DynTarget\n"
                "  def self.make_m(name, val)\n"
                '    instance_eval("def #{name}; #{val}; end")\n'
                "  end\n"
                '  make_m("hello", 123)\n'
                "end\n"
                "dyn_res = DynTarget.hello\n"
                f'File.open("{save_path}", "wb") {{ |f| Marshal.dump([10, 20, 30], f) }}\n'
                f'loaded = File.open("{save_path}", "rb") {{ |f| Marshal.load(f) }}\n'
            )
            ns = exec_namespace()
            ns["RPG"] = RPG
            ns["File"] = File
            ns["Marshal"] = Marshal
            ns.update(_rpg_data.FLAT_NAMES)
            exec(out, ns)
            self.assertIs(ns["is_par"], True)
            self.assertIs(ns["is_auto"], False)
            self.assertIs(ns["is_base"], True)
            self.assertIs(ns["to_scr"], True)
            self.assertEqual(ns["dyn_res"], 123)
            self.assertEqual(list(ns["loaded"]), [10, 20, 30])

    def test_attr_reader_with_custom_setter(self) -> None:
        out = transpile(
            "class WinSel\n"
            "  attr_reader :index\n"
            "  attr_reader :cursor_updated\n"
            "  def initialize\n"
            "    @index = -1\n"
            "    @cursor_updated = 0\n"
            "  end\n"
            "  def index=(index)\n"
            "    @index = index\n"
            "    @cursor_updated += 1\n"
            "  end\n"
            "  def select(i)\n"
            "    self.index = i\n"
            "  end\n"
            "end\n"
            "ws = WinSel.new\n"
            "ws.select(2)\n"
            "idx_val = ws.index\n"
            "upd_cnt = ws.cursor_updated\n"
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertEqual(ns["idx_val"], 2)
        self.assertEqual(ns["upd_cnt"], 1)

    def test_scoped_modules_include_mro_and_positional_sprintf(self) -> None:
        out = transpile(
            "module Outer\n"
            "  module Mid\n"
            "    VAL = 10\n"
            "  end\n"
            "end\n"
            "module Outer::Mid::Leaf\n"
            "  WIDTH = 640\n"
            "end\n"
            "module InitMod\n"
            "  def initialize(tag)\n"
            "    super()\n"
            "    @tag = tag\n"
            "  end\n"
            "end\n"
            "class BaseWin\n"
            "  def initialize\n"
            "    @base_ok = true\n"
            "  end\n"
            "end\n"
            "class SubWin < BaseWin\n"
            "  include InitMod\n"
            "  include Outer::Mid::Leaf\n"
            "  attr_reader :tag, :base_ok\n"
            "  def w\n"
            "    WIDTH\n"
            "  end\n"
            "  def lazy_vol(s)\n"
            "    @vol = 80\n"
            "    (@true_vol ||= @vol) * s / 100\n"
            "  end\n"
            "end\n"
            'sw = SubWin.new("main")\n'
            "sw_tag = sw.tag\n"
            "sw_base = sw.base_ok\n"
            "sw_w = sw.w\n"
            "sw_vol = sw.lazy_vol(50)\n"
            "cnt = [nil, BaseWin, nil, false].count { |o| o }\n"
            "sq = '\\T[%4$3d\\'%3$02d]'\n"
            "pos_fmt = sprintf(\"%4$3d'%3$02d\", 11, 22, 5, 1)\n"
        )
        ns = exec_namespace()
        ns["sprintf"] = ruby.sprintf
        exec(out, ns)
        self.assertEqual(str(ns["sw_tag"]), "main")
        self.assertEqual(ns["sw_base"], True)
        self.assertEqual(ns["sw_w"], 640)
        self.assertEqual(ns["sw_vol"], 40)
        self.assertEqual(ns["cnt"], 1)
        self.assertEqual(str(ns["sq"]), "\\T[%4$3d'%3$02d]")
        self.assertEqual(str(ns["pos_fmt"]), "  1'05")

    def test_integer_bit_subscript_and_range_slice(self) -> None:
        out = transpile(
            "b0 = 0[0]\n"
            "b1 = 0[1]\n"
            "f0 = 5[0]\n"
            "f1 = 5[1]\n"
            "f2 = 5[2]\n"
            "fn = 5[-1]\n"
            's_tail = "Actor12"["actor".length..-1].to_i\n'
            's_mid = "abcdef"[1..3]\n'
            's_ex = "abcdef"[1...3]\n'
            "a_tail = [10, 20, 30, 40][1..-1]\n"
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertEqual((ns["b0"], ns["b1"]), (0, 0))
        self.assertEqual((ns["f0"], ns["f1"], ns["f2"], ns["fn"]), (1, 0, 1, 0))
        self.assertEqual(ns["s_tail"], 12)
        self.assertEqual(str(ns["s_mid"]), "bcd")
        self.assertEqual(str(ns["s_ex"]), "bc")
        self.assertEqual(list(ns["a_tail"]), [20, 30, 40])

    def test_attr_starting_with_set_not_stripped_on_assign(self) -> None:
        out = transpile(
            "class Holder\n"
            "  attr_accessor :set_damage\n"
            "  def initialize; @set_damage = true; end\n"
            "end\n"
            "h = Holder.new\n"
            "before = h.set_damage\n"
            "h.set_damage = false\n"
            "after = h.set_damage\n"
        )
        ns = exec_namespace()
        exec(out, ns)
        self.assertTrue(ns["before"])
        self.assertFalse(ns["after"])

    def test_graphics_freeze_not_stripped(self) -> None:
        out = transpile("Graphics.freeze\nx = 'hi'.freeze\n")
        self.assertIn("Graphics.freeze()", out)
        self.assertNotIn(".freeze()", out.replace("Graphics.freeze()", ""))

    def test_renderable_rgss_props_isolated_from_ruby_ivars(self) -> None:
        from engine.core.renderables import Sprite, Window

        class _TestBack(Sprite):
            def init_base(self) -> None:
                self._zoom_x = 1.2
                self._zoom_y = 1.2
                self._mirror = True
                self._x = 100

            def tick(self, cam: float) -> None:
                self.zoom_x = self._zoom_x * cam
                self.zoom_y = self._zoom_y * cam
                self.mirror = False
                self.x = self._x + 5

        sp = _TestBack()
        try:
            sp.init_base()
            for _ in range(10):
                sp.tick(0.9)
            self.assertAlmostEqual(sp._zoom_x, 1.2)
            self.assertAlmostEqual(sp.zoom_x(), 1.08)
            self.assertEqual(sp._mirror, True)
            self.assertEqual(sp.mirror(), False)
            self.assertEqual(sp._x, 100)
            self.assertEqual(sp.x(), 105)
        finally:
            sp.dispose()

        w = Window(10, 20, 200, 100)
        try:
            w._width = 999
            self.assertEqual(w.width(), 200)
            self.assertEqual(w._width, 999)
            w.opacity = 999
            self.assertEqual(w.opacity(), 255)
            w.opacity = -20
            self.assertEqual(w.opacity(), 0)
            w.openness = 300
            self.assertEqual(w.openness(), 255)
        finally:
            w.dispose()

        s2 = Sprite()
        try:
            s2.opacity = 500
            self.assertEqual(s2.opacity(), 255)
            s2.opacity = s2.opacity() - 10
            self.assertEqual(s2.opacity(), 245)
            s2.opacity = -50
            self.assertEqual(s2.opacity(), 0)
        finally:
            s2.dispose()

    def test_table_out_of_bounds_returns_nil(self) -> None:
        from engine.builtin import Table

        t = Table(2, 8)
        t[0, 0] = 42
        t[1, 7] = -1
        t[5, 0] = 999  # out-of-bounds write is a no-op
        self.assertEqual(t[0, 0], 42)
        self.assertEqual(t[1, 7], -1)
        self.assertIsNone(t[2, 0])  # previously wrapped into (0, 1)!
        self.assertIsNone(t[3, 5])  # exact Sprite_Base#animation_set_sprites crash
        self.assertIsNone(t[-1, 0])
        self.assertIsNone(t[0, -1])
        self.assertIsNone(t[0, 8])

    def test_tas_frame_accurate_roundtrip(self) -> None:
        import os
        import tempfile
        import types

        import sdl2

        from engine.core.input import Input
        from engine.ruby.functions import rand, set_initial_seed
        from engine.tas import TASPlayer

        def _mk_key(etype: int, sym: int, repeat: int = 0) -> Any:
            ev = types.SimpleNamespace()
            ev.type = etype
            ev.key = types.SimpleNamespace(
                keysym=types.SimpleNamespace(sym=sym),
                repeat=repeat,
            )
            return ev

        all_syms = tuple(sorted(Input._KEY_MAP.keys()))

        def _snapshot() -> tuple:
            return (
                tuple(s for s in all_syms if Input.press(s)),
                tuple(s for s in all_syms if Input.trigger(s)),
                tuple(s for s in all_syms if Input.repeat(s)),
                Input.dir4(),
                Input.dir8(),
                rand(100000),
            )

        # 1. Live SDL2 recording with simultaneous/overlapping/sub-frame/repeat inputs
        Input.reset_state()
        set_initial_seed(987654321)
        startup_rand_live = rand(100000)

        scripted_sdl: dict[int, list[Any]] = {
            # Sub-frame tap (<16ms KEYDOWN + KEYUP in same poll)
            5: [_mk_key(sdl2.SDL_KEYDOWN, sdl2.SDLK_z), _mk_key(sdl2.SDL_KEYUP, sdl2.SDLK_z)],
            # Hold LSHIFT (maps to both A and SHIFT) across overlapping movements
            10: [_mk_key(sdl2.SDL_KEYDOWN, sdl2.SDLK_LSHIFT)],
            # Hold RIGHT long enough to trigger auto-repeat (24f, 30f, 36f)
            12: [_mk_key(sdl2.SDL_KEYDOWN, sdl2.SDLK_RIGHT)],
            # OS key-repeat event must not double-trigger
            18: [_mk_key(sdl2.SDL_KEYDOWN, sdl2.SDLK_RIGHT, repeat=1)],
            # Press 's' (maps to BOTH DOWN and Y -> diagonal dir8 == 3 while holding RIGHT+SHIFT!)
            20: [_mk_key(sdl2.SDL_KEYDOWN, sdl2.SDLK_s)],
            32: [_mk_key(sdl2.SDL_KEYUP, sdl2.SDLK_s)],
            # Hold Z then release+re-press Z inside the same frame 42
            38: [_mk_key(sdl2.SDL_KEYDOWN, sdl2.SDLK_z)],
            42: [_mk_key(sdl2.SDL_KEYUP, sdl2.SDLK_z), _mk_key(sdl2.SDL_KEYDOWN, sdl2.SDLK_z)],
            46: [_mk_key(sdl2.SDL_KEYUP, sdl2.SDLK_z)],
            52: [_mk_key(sdl2.SDL_KEYUP, sdl2.SDLK_RIGHT)],
            55: [_mk_key(sdl2.SDL_KEYUP, sdl2.SDLK_LSHIFT)],
        }

        live_frames: list[tuple] = []
        for f in range(65):
            Input._process_sdl_events(scripted_sdl.get(f, []))
            live_frames.append(_snapshot())

        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as tf:
            tas_path = tf.name
        try:
            Input.export_tas_script(tas_path)

            # 2. Replay through TASPlayer (including pre-boot RNG seed!)
            Input.reset_state()
            set_initial_seed(111)  # intentionally scramble before TASPlayer loads
            player = TASPlayer(tas_path)
            startup_rand_tas = rand(100000)
            self.assertEqual(startup_rand_tas, startup_rand_live)

            tas_frames: list[tuple] = []
            for f in range(65):
                player.update()
                tas_frames.append(_snapshot())

            self.assertEqual(tas_frames, live_frames)
        finally:
            Input.reset_state()
            if os.path.exists(tas_path):
                os.unlink(tas_path)

    def test_ruby19_compat_fixes(self) -> None:
        from engine.builtin import Table
        from engine.core.font import Font
        from engine.ruby import RUBY_PLATFORM, RUBY_VERSION, RubyString, _DeferredSelfNew
        from engine.ruby._globals import g

        # 1. Regex non-match clears $1..$9 (prevents infinite `loop { s = s.sub(...) ; break unless $1 }`)
        out = transpile(
            "class SubRunner\n"
            "  def run_sub\n"
            "    s = 'hello <s>1+2</s> world <s>3+4</s>'\n"
            "    iters = 0\n"
            "    loop do\n"
            "      iters += 1\n"
            "      s = s.sub(/<s>(.+?)<\\/s>/i) { eval($1).to_s }\n"
            "      break unless $1\n"
            "      break if iters > 10\n"
            "    end\n"
            "    bytes = []\n"
            "    'ABC'.each_byte { |b| break if b == 67; bytes << b }\n"
            "    [s, iters, $1, bytes]\n"
            "  end\n"
            "end\n"
            "res = SubRunner.new.run_sub\n"
        )
        ns = exec_namespace()
        ns["g"] = g
        ns["loop"] = ruby.loop
        ns["_re_compile"] = ruby._re_compile
        ns["eval"] = lambda x: eval(str(x))
        exec(out, ns)
        s_out, iters_out, after_g1, bytes_out = ns["res"]
        self.assertEqual(str(s_out), "hello 3 world 7")
        self.assertEqual(iters_out, 3)
        self.assertIsNone(after_g1)
        self.assertEqual(list(bytes_out), [65, 66])

        # 2. public_method_defined?, deferred class-body self.new, Kernel reopen, non-invoking defined?
        out2 = transpile(
            "class Ctx\n"
            "  @@inst = self.new\n"
            "  def self.instance\n"
            "    @@inst\n"
            "  end\n"
            "  def ping\n"
            "    :pong\n"
            "  end\n"
            "end\n"
            "module Kernel\n"
            "  def test_kernel_ver\n"
            "    return 3 if defined?(DummyMod.nil_returning_method)\n"
            "    1\n"
            "  end\n"
            "end\n"
            "has_ping = Ctx.public_method_defined?(:ping)\n"
            "has_nope = Ctx.public_method_defined?(:nope)\n"
            "inst_ok = Ctx.instance.is_a?(Ctx)\n"
            "kver = test_kernel_ver\n"
            "oid = Ctx.instance.object_id\n"
        )

        class DummyMod:
            called = False

            @staticmethod
            def nil_returning_method():
                DummyMod.called = True
                return None

        ns2 = exec_namespace()
        ns2["_DeferredSelfNew"] = _DeferredSelfNew
        ns2["_defined"] = ruby._defined
        ns2["DummyMod"] = DummyMod
        ns2["Kernel"] = ruby.Kernel
        try:
            exec(out2, ns2)
            self.assertTrue(ns2["has_ping"])
            self.assertFalse(ns2["has_nope"])
            self.assertTrue(ns2["inst_ok"])
            self.assertEqual(ns2["kver"], 3)
            self.assertFalse(DummyMod.called)
            self.assertIsInstance(ns2["oid"], int)
        finally:
            if hasattr(ruby.RubyObject, "test_kernel_ver"):
                delattr(ruby.RubyObject, "test_kernel_ver")
            if hasattr(ruby.Kernel, "test_kernel_ver"):
                delattr(ruby.Kernel, "test_kernel_ver")

        # 3. RUBY_PLATFORM / RUBY_VERSION
        self.assertEqual(str(RUBY_PLATFORM), "i386-mingw32")
        self.assertIsInstance(RUBY_PLATFORM, RubyString)
        self.assertEqual(str(RUBY_VERSION), "1.9.2")

        # 4. Table#clone / dup independence
        t = Table(3, 2)
        t[1, 1] = 77
        t2 = t.clone()
        t2[1, 1] = 99
        self.assertEqual(t[1, 1], 77)
        self.assertEqual(t2[1, 1], 99)

        # 5. Font.default_size = N does not clobber Font.default_size() getter
        orig_sz = Font.default_size()
        try:
            Font.default_size = 20
            self.assertEqual(Font.default_size(), 20)
        finally:
            Font.default_size = orig_sz
            self.assertEqual(Font.default_size(), orig_sz)

        # 6. Immutable builtin reopen (SyntaxError), Hash(default), module GC reopen,
        #    private_class_method, BasicObject + _KernelMethod bool, RubySystemExit#status
        from engine.ruby.exceptions import RubySystemExit

        out3 = transpile(
            "class SyntaxError\n"
            "  def self.inherited(sub); end\n"
            "  private_class_method :inherited\n"
            "  def custom_tag; :ok; end\n"
            "end\n"
            "module GC\n"
            "  def self.ping; :gc_ok; end\n"
            "end\n"
            "h = Hash.new('')\n"
            "h_miss = h[99]\n"
            "h_len = h.size\n"
            "h_dup_miss = h.dup[100]\n"
            "module Kernel\n"
            "  def test_has_basic?\n"
            "    defined? BasicObject\n"
            "  end\n"
            "end\n"
            "basic_ok = test_has_basic? ? true : false\n"
        )
        ns3 = exec_namespace()
        ns3["SyntaxError"] = ruby.SyntaxError
        ns3["GC"] = ruby.GC
        ns3["Kernel"] = ruby.Kernel
        ns3["BasicObject"] = ruby.RubyObject
        ns3["private_class_method"] = ruby.private_class_method
        ns3["_defined"] = ruby._defined
        try:
            exec(out3, ns3)
            self.assertEqual(ns3["GC"].ping(), "gc_ok")
            self.assertEqual(str(ns3["h_miss"]), "")
            self.assertEqual(ns3["h_len"], 0)
            self.assertEqual(str(ns3["h_dup_miss"]), "")
            self.assertTrue(ns3["basic_ok"])
        finally:
            for cls, attr in (
                (ruby.GC, "ping"),
                (ruby.RubyObject, "test_has_basic_is"),
                (ruby.Kernel, "test_has_basic_is"),
            ):
                if hasattr(cls, attr):
                    delattr(cls, attr)

        se0 = RubySystemExit(0)
        se1 = RubySystemExit(1)
        self.assertIsInstance(se0, SystemExit)
        self.assertEqual(se0.status(), 0)
        self.assertTrue(se0.success_is())
        self.assertEqual(se1.status(), 1)
        self.assertFalse(se1.success_is())

        # 7. Legacy RGSS integer button codes in Input (event command 111 type 11)
        from engine.core.input import Input

        self.assertEqual(Input._normalize(2), "DOWN")
        self.assertEqual(Input._normalize(4), "LEFT")
        self.assertEqual(Input._normalize(6), "RIGHT")
        self.assertEqual(Input._normalize(8), "UP")
        self.assertEqual(Input._normalize(11), "A")
        self.assertEqual(Input._normalize(12), "B")
        self.assertEqual(Input._normalize(13), "C")
        self.assertEqual(Input._normalize(17), "L")
        self.assertEqual(Input._normalize(18), "R")
        self.assertEqual(Input._normalize(21), "SHIFT")
        self.assertEqual(Input._normalize(29), "F9")
        Input.reset_state()
        try:
            Input._apply_and_record_symbols({"UP"})
            self.assertTrue(Input.press_is(8))
            self.assertTrue(Input.trigger_is(8))
            self.assertTrue(Input.repeat_is(8))
            self.assertFalse(Input.press_is(2))
        finally:
            Input.reset_state()

        # 8. Post-test begin..end while/until vs pre-test modifier loops
        out4 = transpile(
            "class Interp\n"
            "  def rewind_loop(indents, start)\n"
            "    idx = start\n"
            "    target = indents[idx]\n"
            "    begin\n"
            "      idx -= 1\n"
            "    end until indents[idx] == target\n"
            "    idx\n"
            "  end\n"
            "end\n"
            "r_413 = Interp.new.rewind_loop([0, 1, 1, 0], 3)\n"
            "dw = 0\n"
            "begin\n"
            "  dw += 1\n"
            "end while false\n"
            "du = 0\n"
            "begin\n"
            "  du += 1\n"
            "  next if du == 1\n"
            "end until du >= 2\n"
            "pre_w = 0\n"
            "pre_w += 1 while false\n"
            "pre_u = 0\n"
            "pre_u += 1 until true\n"
        )
        ns4 = exec_namespace()
        exec(out4, ns4)
        self.assertEqual(ns4["r_413"], 0)
        self.assertEqual(ns4["dw"], 1)
        self.assertEqual(ns4["du"], 2)
        self.assertEqual(ns4["pre_w"], 0)
        self.assertEqual(ns4["pre_u"], 0)

        # 9. Renderable#set_viewport / Window / Plane super() setter dispatch
        from engine.core.renderables import Plane, Renderable, Viewport, Window

        out5 = transpile(
            "class SubWin < Window\n"
            "  def viewport=(v)\n"
            "    super(v)\n"
            "    @seen_vp = v\n"
            "  end\n"
            "  def seen_vp; @seen_vp; end\n"
            "end\n"
            "w = SubWin.new(0, 0, 100, 50)\n"
            "vp = Viewport.new(0, 0, 64, 64)\n"
            "w.viewport = vp\n"
            "res_vp = w.viewport\n"
            "res_seen = w.seen_vp\n"
            "w.dispose\n"
            "vp.dispose\n"
        )
        ns5 = exec_namespace()
        ns5["Window"] = Window
        ns5["Viewport"] = Viewport
        ns5["_RGSS"].Window = Window
        ns5["_RGSS"].Viewport = Viewport
        exec(out5, ns5)
        self.assertIs(ns5["res_vp"](), ns5["vp"])
        self.assertIs(ns5["res_seen"](), ns5["vp"])
        self.assertTrue(hasattr(Renderable, "set_viewport"))
        self.assertTrue(hasattr(Plane, "set_bitmap"))
        self.assertTrue(hasattr(Window, "set_windowskin"))

        # 10. _make_callable (_C / _CallableBool / _CallableNone) Marshal roundtrip
        #     + load_crash_state reading from a .tar.gz crash bundle
        import io
        import tarfile
        import tempfile

        from engine.rgss.functions import _make_callable, load_crash_state
        from engine.ruby import Marshal, g

        c_int = _make_callable(42)
        c_str = _make_callable(ruby.RubyString("hero"))
        c_bool = _make_callable(True)
        c_none = _make_callable(None)
        payload = ruby.Hash({"i": c_int, "s": c_str, "b": c_bool, "n": c_none})
        buf = io.BytesIO()
        Marshal.dump(payload, buf)
        loaded = Marshal.load(io.BytesIO(buf.getvalue()))
        self.assertEqual(loaded["i"], 42)
        self.assertEqual(str(loaded["s"]), "hero")
        self.assertIs(loaded["b"], True)
        self.assertIsNone(loaded["n"])

        with tempfile.TemporaryDirectory() as td:
            tar_path = os.path.join(td, "crash_test.tar.gz")
            state_buf = io.BytesIO()
            Marshal.dump(ruby.Hash({"_test_bundle_key": 777}), state_buf)
            state_bytes = state_buf.getvalue()
            with tarfile.open(tar_path, "w:gz") as tf:
                ti = tarfile.TarInfo("crash_state.bin")
                ti.size = len(state_bytes)
                tf.addfile(ti, io.BytesIO(state_bytes))
            try:
                self.assertTrue(load_crash_state(tar_path, {}))
                self.assertEqual(getattr(g, "_test_bundle_key", None), 777)
            finally:
                if hasattr(g, "_test_bundle_key"):
                    delattr(g, "_test_bundle_key")

        # 11. Class/module constant ||= prescan + blockless Integer#times/upto/downto
        out6 = transpile(
            "module ModConstOr\n"
            "  TABLE ||= {}\n"
            "  TABLE[1] = 'ch1'\n"
            "end\n"
            "module ModConstOr\n"
            "  def self.fetch(k)\n"
            "    TABLE[k]\n"
            "  end\n"
            "end\n"
            "m_val = ModConstOr.fetch(1)\n"
            "best = 5.times.max_by { |i| i == 3 ? 100 : i }\n"
            "up_arr = 2.upto(4).to_a\n"
            "dn_arr = 4.downto(2).to_a\n"
        )
        ns6 = exec_namespace()
        exec(out6, ns6)
        self.assertEqual(str(ns6["m_val"]), "ch1")
        self.assertEqual(ns6["best"], 3)
        self.assertEqual(list(ns6["up_arr"]), [2, 3, 4])
        self.assertEqual(list(ns6["dn_arr"]), [4, 3, 2])

        # 12. Relative saves route into <game_dir>/.snakeoil/saves without
        # touching original <game_dir>/Save*.rvdata2 or repo cwd
        from engine.rgss import archive as _arch
        from engine.rgss.mocks import Dir as _Dir
        from engine.rgss.mocks import File as _File

        prev_game_dir = _arch._game_dir
        with tempfile.TemporaryDirectory() as gdir:
            try:
                # Plant an original Windows save and a game asset in <game_dir>
                orig_save = os.path.join(gdir, "Save01.rvdata2")
                with open(orig_save, "wb") as fp:
                    fp.write(b"\x04\x08WINDOWS_ORIGINAL")
                with open(os.path.join(gdir, "Game.ini"), "w") as fp:
                    fp.write("[Game]\nTitle=Test\n")

                _arch._game_dir = gdir
                # Save glob must not expose incompatible Windows save
                self.assertEqual(list(_Dir.glob("Save*.rvdata2")), [])
                self.assertFalse(_File.exist("Save01.rvdata2"))
                # Non-save asset read still falls back to <game_dir>
                self.assertTrue(_File.exist("Game.ini"))
                # Writing Save01.rvdata2 goes to <game_dir>/.snakeoil/saves/
                _File.write("Save01.rvdata2", b"SNAKEOIL_SAVE")
                self.assertTrue(_File.exist("Save01.rvdata2"))
                self.assertEqual([str(x) for x in _Dir.glob("Save*.rvdata2")], ["Save01.rvdata2"])
                self.assertEqual(str(_File.read("Save01.rvdata2")), "SNAKEOIL_SAVE")
                # Original Windows save untouched
                with open(orig_save, "rb") as fp:
                    self.assertEqual(fp.read(), b"\x04\x08WINDOWS_ORIGINAL")
            finally:
                _arch._game_dir = prev_game_dir

        # 13. Sprite#flash and Viewport#flash (color decay + nil hide)
        from engine.core.renderables import Color as _Color
        from engine.core.renderables import Sprite as _Sprite
        from engine.core.renderables import Viewport as _Viewport

        vp = _Viewport(0, 0, 320, 240)
        sp = _Sprite(vp)
        try:
            sp.flash(_Color(255, 0, 0, 200), 3)
            self.assertEqual(sp._flash_duration, 3)
            self.assertFalse(sp._flash_hide)
            sp.update()
            self.assertEqual(sp._flash_duration, 2)
            sp.flash(None, 2)
            self.assertTrue(sp._flash_hide)
            sp.update()
            sp.update()
            self.assertEqual(sp._flash_duration, 0)
            self.assertFalse(sp._flash_hide)

            vp.flash(_Color(255, 255, 255, 128), 2)
            self.assertEqual(vp._flash_duration, 2)
            vp.update()
            vp.update()
            self.assertEqual(vp._flash_duration, 0)
            vp.flash(None, 1)
            self.assertTrue(vp._flash_hide)
            vp.update()
            self.assertFalse(vp._flash_hide)
        finally:
            sp.dispose()
            vp.dispose()

        # 14. Static-audit batch: Hash#each_pair, Zlib.crc32, Class#superclass,
        #     Time#usec, Exception#backtrace/message, Object#untaint, RGSSReset
        out7 = transpile(
            "pairs = []\n"
            "{ a: 1, b: 2 }.each_pair { |k, v| pairs << [k, v] }\n"
            "crc = Zlib.crc32('hello')\n"
            "class SupA; end\n"
            "class SupB < SupA; end\n"
            "sup_chain = [SupB.superclass == SupA, SupA.superclass == Object]\n"
            "u = Time.at(1234.5).usec\n"
            "ut = [SupB.untaint == SupB, 'abc'.untaint == 'abc', [1].untaint == [1], {x: 1}.untaint == {x: 1}]\n"
            "bt_ok = false\n"
            "begin\n"
            "  raise RGSSError.new('boom')\n"
            "rescue RGSSError => e\n"
            "  bt_ok = (e.message == 'boom' && e.backtrace.is_a?(Array) && !e.backtrace.empty?)\n"
            "end\n"
            "reset_ok = RGSSReset < Exception && !(RGSSReset < StandardError)\n"
        )
        ns7 = exec_namespace()
        exec(out7, ns7)
        self.assertEqual(len(ns7["pairs"]), 2)
        self.assertEqual(ns7["crc"], 0x3610A686)
        self.assertEqual(list(ns7["sup_chain"]), [True, True])
        self.assertEqual(ns7["u"], 500000)
        self.assertEqual(list(ns7["ut"]), [True, True, True, True])
        self.assertTrue(ns7["bt_ok"])
        self.assertTrue(ns7["reset_ok"])

        # 15. RGSS3 z-order: creation order for equal-z Viewports/Windows,
        #     y-sort only for Sprites
        from engine.core.graphics import _element_sort_key
        from engine.core.renderables import Window as _Window

        w_early = _Window(0, 0, 100, 100)  # z=100, no viewport, created BEFORE vp_info
        vp_info = _Viewport(0, 0, 640, 480)
        vp_info.z = 100
        w_in_vp = _Window(0, 0, 100, 100)
        w_in_vp.viewport = vp_info  # z=100, inside vp_info
        w_late = _Window(0, 0, 100, 100)  # z=100, no viewport, created AFTER vp_info
        s_top = _Sprite(vp_info)
        s_top.z = 50
        s_top.y = 10
        s_bot = _Sprite(vp_info)
        s_bot.z = 50
        s_bot.y = 200
        try:
            self.assertLess(_element_sort_key(w_early), _element_sort_key(w_in_vp))
            self.assertLess(_element_sort_key(w_in_vp), _element_sort_key(vp_info))
            self.assertLess(_element_sort_key(vp_info), _element_sort_key(w_late))
            self.assertLess(_element_sort_key(s_top), _element_sort_key(s_bot))
        finally:
            for obj in (w_early, w_in_vp, w_late, s_top, s_bot, vp_info):
                obj.dispose()

        # 16. Ruby local-variable hoisting across untaken if branches + Array#*
        out8 = transpile(
            "class HoistTest\n"
            "  def run(flag)\n"
            "    if flag\n"
            "      members = [1, nil, 2]\n"
            "    end\n"
            "    if members\n"
            "      (members * 2).compact\n"
            "    else\n"
            "      ([7] * 3).compact\n"
            "    end\n"
            "  end\n"
            "end\n"
            "h_false = HoistTest.new.run(false)\n"
            "h_true = HoistTest.new.run(true)\n"
            "h_join = [1, 2, 3] * '-'\n"
        )
        ns8 = exec_namespace()
        exec(out8, ns8)
        self.assertEqual(list(ns8["h_false"]), [7, 7, 7])
        self.assertEqual(list(ns8["h_true"]), [1, 2, 1, 2])
        self.assertEqual(str(ns8["h_join"]), "1-2-3")

        # 17. NilClass#to_i / to_f / to_s (nil.to_i == 0, nil.to_f == 0.0, nil.to_s == "")
        self.assertEqual(ruby._to_i(None), 0)
        self.assertEqual(ruby._to_f(None), 0.0)
        self.assertEqual(str(ruby._to_s(None)), "")
        self.assertEqual(ruby._to_i("42abc"), 42)
        self.assertEqual(ruby._to_f("3.5x"), 3.5)

        # 18. Game #5 compat: class-setter +=, ($glob ||= {})[:k] = v,
        #     Array#pack("xN"), class << X constants, Module#name, class-body @ivar
        out9 = transpile(
            "module ModAug\n"
            "  class << self\n"
            "    STEP = 3\n"
            "    def cnt\n"
            "      @cnt = 0 if @cnt == nil\n"
            "      @cnt\n"
            "    end\n"
            "    def cnt=(v)\n"
            "      @cnt = v\n"
            "    end\n"
            "    def bump\n"
            "      ModAug.cnt += STEP\n"
            "    end\n"
            "  end\n"
            "  unless @init_done\n"
            "    @init_done = true\n"
            "  end\n"
            "end\n"
            "($test_imp ||= {})[:ok] = true\n"
            "ModAug.bump\n"
            "ModAug.bump\n"
            "cnt_val = ModAug.cnt\n"
            "mod_name = ModAug.name\n"
            "imp_ok = $test_imp[:ok]\n"
            "pad = [].pack('x8')\n"
        )
        ns9 = exec_namespace()
        exec(out9, ns9)
        self.assertEqual(ns9["cnt_val"], 6)
        self.assertEqual(str(ns9["mod_name"]), "ModAug")
        self.assertTrue(ns9["imp_ok"])
        self.assertEqual(len(ns9["pad"]), 8)
        self.assertEqual(str(ns9["pad"]), "\x00" * 8)

        # 19. String#scan with block, Array#find_index, _CallableBool ^,
        #     and non-inherited Ruby class-instance variables
        out10 = transpile(
            "found = []\n"
            "'<a1><b2>'.scan(/<(\\w+)>/) { |m| found << m[0] }\n"
            "idx = [[10, 'x'], [20, 'y']].find_index { |p| p[0] == 20 }\n"
            "class CivParent\n"
            "  unless @flag\n"
            "    @flag = true\n"
            "  end\n"
            "end\n"
            "class CivChild < CivParent\n"
            "  unless @flag\n"
            "    CHILD_RAN = true\n"
            "    @flag = true\n"
            "  end\n"
            "end\n"
            "child_ok = CivChild::CHILD_RAN\n"
        )
        ns10 = exec_namespace()
        exec(out10, ns10)
        self.assertEqual([str(x) for x in ns10["found"]], ["a1", "b2"])
        self.assertEqual(ns10["idx"], 1)
        self.assertTrue(ns10["child_ok"])
        from engine.rgss.functions import _CallableBool

        self.assertTrue(_CallableBool(True) ^ False)
        self.assertFalse(_CallableBool(True) ^ True)
        self.assertTrue(False ^ _CallableBool(True))


if __name__ == "__main__":
    unittest.main(verbosity=2)
