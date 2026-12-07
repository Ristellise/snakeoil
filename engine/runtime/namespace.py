"""Canonical shared namespace builder for executing transpiled RGSS3 Ruby scripts.

Shared across ``main.py`` (full runtime with ``engine.core`` & ``engine.rgss``)
and headless test suites (``tools/conformance.py``, ``tools/misc_test.py``) so
all Ruby stdlib types, exceptions, macros, and transpiler helpers live in one
authoritative table.
"""

from __future__ import annotations

import re as _re
import types as _types
from typing import Any

_UNSET = object()


def _ruby_exit(status: Any = 0) -> None:
    """Ruby ``Kernel#exit`` — raises ``RubySystemExit`` (with ``#status`` / ``#success?``)."""
    from engine.ruby.exceptions import RubySystemExit

    if status is True:
        code: Any = 0
    elif status is False:
        code = 1
    else:
        code = status
    raise RubySystemExit(code)


def build_script_namespace(*, include_rgss: bool = True) -> dict[str, Any]:
    """Build an execution namespace for transpiled Ruby code.

    When ``include_rgss=True``, includes all RGSS3 engine classes (``Sprite``,
    ``Window``, ``Graphics``, ``RPG::*``, ``File``/``Dir``, ``Win32API``, etc.)
    without opening an SDL window until ``Graphics.init()`` is called.
    When ``include_rgss=False``, builds a lightweight pure-Ruby + value-types
    namespace suitable for fast unit/conformance tests.
    """
    import engine.builtin as builtin
    import engine.ruby as ruby
    from engine.core import block_iter
    from engine.ruby.eval_ops import _is_block

    if include_rgss:
        import engine.core as core
        import engine.rgss as rgss
        from engine.win32 import DL, Win32API

        rgss_mod: Any = core
    else:
        rgss_mod = _types.SimpleNamespace(
            each=block_iter.each,
            times=block_iter.times,
            upto=block_iter.upto,
            downto=block_iter.downto,
        )

    ns: dict[str, Any] = {
        "_RGSS": rgss_mod,
        "re": _re,
        # --- Ruby stdlib & globals (engine.ruby) ---
        "g": ruby.g,
        "Hash": ruby.Hash,
        "Array": ruby.Array,
        "RubyString": ruby.RubyString,
        "Time": ruby.Time,
        "Marshal": ruby.Marshal,
        "Math": ruby.Math,
        "GC": ruby.GC,
        "Zlib": ruby.Zlib,
        "Fiber": ruby.Fiber,
        "FiberError": ruby.FiberError,
        # --- Exceptions ---
        "StandardError": ruby.StandardError,
        "RGSSError": ruby.RGSSError,
        "RGSSReset": ruby.RGSSReset,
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
        "SystemExit": ruby.RubySystemExit,
        "exit": _ruby_exit,
        "Errno": ruby.Errno,
        # --- Core Ruby classes, modules & constants ---
        "TOPLEVEL_BINDING": ruby.TOPLEVEL_BINDING,
        "Class": type,
        "Module": type,
        "RUBY_PLATFORM": ruby.RUBY_PLATFORM,
        "RUBY_VERSION": ruby.RUBY_VERSION,
        "RUBY_ENGINE": ruby.RUBY_ENGINE,
        "RUBY_RELEASE_DATE": ruby.RUBY_RELEASE_DATE,
        "RUBY_PATCHLEVEL": ruby.RUBY_PATCHLEVEL,
        "Enumerable": ruby.Enumerable,
        "Comparable": ruby.Comparable,
        "Kernel": ruby.Kernel,
        "Singleton": ruby.Singleton,
        "BasicObject": ruby.RubyObject,
        "RubyObject": ruby.RubyObject,
        "String": ruby.String,
        "Integer": ruby.Integer,
        "Float": ruby.Float,
        "Numeric": ruby.Numeric,
        "Rational": ruby.Rational,
        "Object": ruby.Object,
        "NilClass": ruby.NilClass,
        "TrueClass": ruby.TrueClass,
        "FalseClass": ruby.FalseClass,
        "Symbol": ruby.Symbol,
        "Proc": ruby.Proc,
        "Range": ruby.Range,
        "Regexp": ruby.Regexp,
        "Struct": ruby.Struct,
        # --- Kernel & transpiler runtime helpers ---
        "RE_MATCH": ruby.RE_MATCH,
        "raise_": ruby.raise_,
        "p": ruby.p,
        "puts": ruby.puts,
        "proc": ruby.proc,
        "caller": ruby.caller,
        "sprintf": ruby.sprintf,
        "loop": ruby.loop,
        "rand": ruby.rand,
        "srand": ruby.srand,
        "eval": ruby.ruby_eval,
        "_rescue": ruby._rescue,
        "_next_block": ruby._next_block,
        "_break_block": ruby._break_block,
        "_aget": ruby._aget,
        "_aset": ruby._aset,
        "_ruby_slice": ruby._ruby_slice,
        "_ruby_truthy": ruby._ruby_truthy,
        "_cmp": ruby._cmp,
        "_ruby_div": ruby._ruby_div,
        "_ruby_eq": ruby._ruby_eq,
        "_ruby_unpack_first": ruby._ruby_unpack_first,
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
        "_re_compile": ruby._re_compile,
        "_augassign_attr": ruby._augassign_attr,
        "_register_scoped": ruby._register_scoped,
        "_self_ref": ruby._self_ref,
        "_instance_methods": ruby._instance_methods,
        # --- Class/module macros & metaprogramming ---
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
        "private_class_method": ruby.private_class_method,
        "public_class_method": ruby.public_class_method,
        "protected": ruby.protected,
        "public": ruby.public,
        "_classmethod": ruby._classmethod,
        "_DeferredSelfNew": ruby._DeferredSelfNew,
        "_reopen_class": ruby._reopen_class,
        "_is_block": _is_block,
        "_UNSET": _UNSET,
        "instance_eval": ruby.instance_eval,
        "class_eval": ruby.class_eval,
        "module_eval": ruby.module_eval,
        "define_method": ruby.define_method,
        # --- Block iterators & control flow ---
        "each": block_iter.each,
        "times": block_iter.times,
        "upto": block_iter.upto,
        "downto": block_iter.downto,
        "BreakFromBlock": block_iter.BreakFromBlock,
        "NextFromBlock": block_iter.NextFromBlock,
        "ReturnFromBlock": block_iter.ReturnFromBlock,
        # --- RGSS value types (Rect, Color, Tone, Table) ---
        "Rect": builtin.Rect,
        "Color": builtin.Color,
        "Tone": builtin.Tone,
        "Table": builtin.Table,
    }

    if include_rgss:
        from engine.rgss import rpg as _rpg_data

        ns.update(
            {
                "Win32API": Win32API,
            "DL": DL,
                "Bitmap": core.Bitmap,
                "Sprite": core.Sprite,
                "Viewport": core.Viewport,
                "Window": core.Window,
                "Plane": core.Plane,
                "Tilemap": core.Tilemap,
                "Graphics": core.Graphics,
                "Input": core.Input,
                "Font": core.Font,
                "Scene_Base": core.Scene_Base,
                "Sprite_Base": core.Sprite_Base,
                "Window_Base": core.Window_Base,
                "load_data": rgss.load_data,
                "save_data": rgss.save_data,
                "msgbox": rgss.msgbox,
                "msgbox_p": rgss.msgbox_p,
                "rgss_main": rgss.rgss_main,
                "rgss_stop": rgss.rgss_stop,
                "Sound": rgss.Sound,
                "Audio": rgss.Audio,
                "Thread": rgss.Thread,
                "File": rgss.File,
                "FileTest": rgss.FileTest,
                "Dir": rgss.Dir,
                "RPG": rgss.RPG,
            }
        )
        ns.update(_rpg_data.FLAT_NAMES)

    return ns
