"""Isolated tests for the Marshal module (deep-copy + file save/load).

Covers the two Marshal use patterns found in scripts/:
  - Phase 1: ``Marshal.load(Marshal.dump(x))`` deep-copy (10 call sites:
    Object#dec, equipment preview, ATB rate cloning, text copy).
  - Phase 2: ``Marshal.dump(obj, file)`` / ``Marshal.load(file)`` save/load
    (5 call sites in 005_DataManager.rb).

Run:
    .venv/Scripts/python.exe tools/marshal_test.py
    .venv/Scripts/python.exe tools/marshal_test.py -v
"""

from __future__ import annotations

import io
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))

from engine.ruby.array import Array
from engine.ruby.hash import Hash
from engine.ruby.string import RubyString
from engine.ruby.marshal import Marshal


# --- Module-level test classes (so __qualname__ is a bare name, matching
#     how real Game_* classes are defined at the top level of the shared
#     exec namespace). ---


class _TestActor:
    def __init__(self) -> None:
        self._name = RubyString("Eric")
        self._hp = 100
        self._skills = Array([1, 2, 3])


class _TestParty:
    def __init__(self) -> None:
        self._members = Array([])
        self._gold = 500


class _TestNode:
    """For cycle tests."""

    def __init__(self) -> None:
        self._next = None


class _TestSystem:
    def __init__(self) -> None:
        self._version = 42


def _ns(*classes: type) -> dict:
    """Build a namespace mapping each class's __qualname__ to itself."""
    ns: dict = {"Array": Array, "Hash": Hash, "RubyString": RubyString}
    for c in classes:
        ns[c.__qualname__] = c
    return ns


# =========================================================================
# Phase 1 — deep-copy: Marshal.load(Marshal.dump(x))
# =========================================================================


class DeepCopyTests(unittest.TestCase):
    """``Marshal.load(Marshal.dump(x))`` must yield an independent deep copy
    that preserves Ruby types (Array/Hash/RubyString)."""

    def test_rubystring(self) -> None:
        s = RubyString("hello")
        c = Marshal.load(Marshal.dump(s))
        self.assertIsInstance(c, RubyString)
        self.assertEqual(c, "hello")
        self.assertIsNot(c, s)

    def test_array_mixed_types(self) -> None:
        a = Array([1, RubyString("x"), 3])
        c = Marshal.load(Marshal.dump(a))
        self.assertIsInstance(c, Array)
        self.assertEqual(c, [1, "x", 3])
        self.assertIsInstance(c[1], RubyString)
        self.assertIsNot(c, a)

    def test_hash_rubystring_keys(self) -> None:
        h = Hash({RubyString("k"): Array([1, 2])})
        c = Marshal.load(Marshal.dump(h))
        self.assertIsInstance(c, Hash)
        k = list(c.keys())[0]
        self.assertIsInstance(k, RubyString)
        self.assertIsInstance(c[k], Array)

    def test_array_of_ints_atb_rate(self) -> None:
        # ATB::START_AP_RATE_PREEMPTIVE = [70, 20]  (scripts/166)
        rate = Array([70, 20])
        c = Marshal.load(Marshal.dump(rate))
        self.assertIsInstance(c, Array)
        self.assertEqual(c, [70, 20])
        self.assertIsNot(c, rate)

    def test_engine_object_ivars(self) -> None:
        a = _TestActor()
        c = Marshal.load(Marshal.dump(a))
        self.assertIsNot(c, a)
        self.assertIsInstance(c._name, RubyString)
        self.assertEqual(c._name, "Eric")
        self.assertEqual(c._hp, 100)
        self.assertIsInstance(c._skills, Array)

    def test_independence(self) -> None:
        a = Array([Array([1, 2]), Array([3, 4])])
        c = Marshal.load(Marshal.dump(a))
        c[0].push(99)
        self.assertEqual(a[0], [1, 2])  # original untouched

    def test_nested_object_in_array(self) -> None:
        p = _TestParty()
        p._members.push(RubyString("Eric"))
        c = Marshal.load(Marshal.dump(p))
        self.assertIsInstance(c._members, Array)
        self.assertIsInstance(c._members[0], RubyString)

    def test_cycle(self) -> None:
        n1 = _TestNode()
        n2 = _TestNode()
        n1._next = n2
        n2._next = n1
        c = Marshal.load(Marshal.dump(n1))
        self.assertIsNot(c, c._next)
        self.assertIs(c._next._next, c)  # cycle preserved


# =========================================================================
# Phase 2 — file save/load: Marshal.dump(obj, io) / Marshal.load(file)
# =========================================================================


class FileIOTests(unittest.TestCase):
    """``Marshal.dump(obj, io)`` writes; ``Marshal.load(file)`` reads back.
    Must round-trip Ruby types and engine objects."""

    def test_dump_returns_io(self) -> None:
        buf = io.BytesIO()
        ret = Marshal.dump(RubyString("x"), buf)
        self.assertIs(ret, buf)

    def test_roundtrip_save_header(self) -> None:
        # make_save_header: Hash{Symbol => Array | String}
        header = Hash({"characters": Array([1, 2]), "playtime_s": RubyString("0:00")})
        buf = io.BytesIO()
        Marshal.dump(header, buf)
        buf.seek(0)
        back = Marshal.load(buf, namespace=_ns())
        self.assertIsInstance(back, Hash)
        self.assertIsInstance(back["characters"], Array)
        self.assertIsInstance(back["playtime_s"], RubyString)
        self.assertEqual(back["playtime_s"], "0:00")

    def test_roundtrip_engine_object(self) -> None:
        a = _TestActor()
        buf = io.BytesIO()
        Marshal.dump(a, buf)
        buf.seek(0)
        c = Marshal.load(buf, namespace=_ns(_TestActor))
        self.assertIsNot(c, a)
        self.assertIsInstance(c._name, RubyString)
        self.assertEqual(c._hp, 100)
        self.assertIsInstance(c._skills, Array)
        self.assertEqual(c._skills, [1, 2, 3])

    def test_two_sequential_dumps_loads(self) -> None:
        # DataManager: dump header; dump contents; load header; load contents
        header = Hash({"playtime_s": RubyString("1:00")})
        contents = Hash({"system": _TestSystem()})
        buf = io.BytesIO()
        Marshal.dump(header, buf)
        Marshal.dump(contents, buf)
        buf.seek(0)
        h2 = Marshal.load(buf, namespace=_ns(_TestSystem))
        c2 = Marshal.load(buf, namespace=_ns(_TestSystem))
        self.assertIsInstance(h2, Hash)
        self.assertEqual(h2["playtime_s"], "1:00")
        self.assertIsInstance(c2["system"], _TestSystem)
        self.assertEqual(c2["system"]._version, 42)

    def test_nested_engine_object_in_hash(self) -> None:
        # make_save_contents: Hash{Symbol => $game_*}
        contents = Hash({"party": _TestParty()})
        buf = io.BytesIO()
        Marshal.dump(contents, buf)
        buf.seek(0)
        back = Marshal.load(buf, namespace=_ns(_TestParty))
        self.assertIsInstance(back["party"], _TestParty)
        self.assertIsInstance(back["party"]._members, Array)

    def test_cycle(self) -> None:
        n1 = _TestNode()
        n2 = _TestNode()
        n1._next = n2
        n2._next = n1
        buf = io.BytesIO()
        Marshal.dump(n1, buf)
        buf.seek(0)
        c = Marshal.load(buf, namespace=_ns(_TestNode))
        self.assertIsNot(c, c._next)
        self.assertIs(c._next._next, c)

    def test_shared_reference_preserved(self) -> None:
        # Same object referenced twice → both refs point to one copy
        shared = RubyString("shared")
        a = Array([shared, shared])
        buf = io.BytesIO()
        Marshal.dump(a, buf)
        buf.seek(0)
        back = Marshal.load(buf, namespace=_ns())
        self.assertIs(back[0], back[1])

    def test_independence_from_source(self) -> None:
        a = _TestActor()
        buf = io.BytesIO()
        Marshal.dump(a, buf)
        buf.seek(0)
        c = Marshal.load(buf, namespace=_ns(_TestActor))
        c._skills.push(99)
        self.assertEqual(a._skills, [1, 2, 3])  # source untouched


if __name__ == "__main__":
    unittest.main(verbosity=2)
