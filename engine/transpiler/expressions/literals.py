"""Literal expression handlers: numbers, strings, arrays, hashes, regex, symbols, heredocs, booleans, nil.

Each ``_resolve_<type>`` method handles one Ruby literal node type. Mixed into
``_ExpressionResolver``; dispatched from ``resolve_expression`` in ``_dispatch``.
"""

from __future__ import annotations

import ast

from tree_sitter import Node


class _LiteralExpressions:
    """Mixin: literal-value ``_resolve_*`` handlers for ``SnakeOilTranspiler``."""

    def _resolve_symbol(self, node: Node) -> ast.expr:
        is_lhs = self._rx_lhs
        prefer_name = self._rx_prefer_name
        val = self.get_text(node).lstrip(":").strip('"').strip("'")
        if prefer_name:
            return ast.Name(
                id=self.sanitize_name(val),
                ctx=ast.Store() if is_lhs else ast.Load(),
            )
        return ast.Constant(value=val)

    def _resolve_regex(self, node: Node) -> ast.expr:
        raw = self.get_text(node)
        flags_str = ""
        pattern = raw
        if raw.startswith("/"):
            rslash = raw.rfind("/")
            if rslash > 0:
                pattern = raw[1:rslash]
                flags_str = raw[rslash + 1 :]
            else:
                pattern = raw[1:]
        args: list[ast.expr] = [ast.Constant(value=pattern)]
        if flags_str:
            args.append(ast.Constant(value=flags_str))
        return ast.Call(
            func=ast.Name(id="_re_compile", ctx=ast.Load()),
            args=args,
            keywords=[],
        )

    def _resolve_integer(self, node: Node) -> ast.expr:
        return ast.Constant(value=int(self.get_text(node), 0))

    def _resolve_float(self, node: Node) -> ast.expr:
        return ast.Constant(value=float(self.get_text(node).replace("_", "")))

    def _resolve_true(self, node: Node) -> ast.expr:
        return ast.Constant(value=True)

    def _resolve_false(self, node: Node) -> ast.expr:
        return ast.Constant(value=False)

    def _resolve_nil(self, node: Node) -> ast.expr:
        return ast.Constant(value=None)

    def _resolve_bare_string(self, node: Node) -> ast.expr:
        return ast.Call(
            func=ast.Name(id="RubyString", ctx=ast.Load()),
            args=[ast.Constant(value=self.get_text(node))],
            keywords=[],
        )

    def _resolve_array(self, node: Node) -> ast.expr:
        elts = [
            self.resolve_expression(c)
            for c in node.children
            if c.is_named and c.type != "comment"
        ]
        return ast.Call(
            func=ast.Name(id="Array", ctx=ast.Load()),
            args=[ast.List(elts=elts, ctx=ast.Load())],
            keywords=[],
        )

    def _resolve_string_array(self, node: Node) -> ast.expr:
        # %w(a b c) -> Array of strings
        elts = [
            ast.Constant(value=self.get_text(c))
            for c in node.children
            if c.type == "bare_string"
        ]
        return ast.Call(
            func=ast.Name(id="Array", ctx=ast.Load()),
            args=[ast.List(elts=elts, ctx=ast.Load())],
            keywords=[],
        )

    def _resolve_symbol_array(self, node: Node) -> ast.expr:
        # %i(a b c) -> Array of symbol strings
        elts = [
            ast.Constant(value=self.get_text(c))
            for c in node.children
            if c.type == "bare_symbol"
        ]
        return ast.Call(
            func=ast.Name(id="Array", ctx=ast.Load()),
            args=[ast.List(elts=elts, ctx=ast.Load())],
            keywords=[],
        )

    def _resolve_heredoc_beginning(self, node: Node) -> ast.expr:
        # The heredoc body is a sibling of the enclosing statement
        sibling = node.next_named_sibling
        if sibling is None or sibling.type != "heredoc_body":
            parent = node.parent
            while parent is not None:
                sib = parent.next_named_sibling
                if sib and sib.type == "heredoc_body":
                    sibling = sib
                    break
                parent = parent.parent
        if sibling and sibling.type == "heredoc_body":
            content_node = None
            for child in sibling.children:
                if child.type == "heredoc_content":
                    content_node = child
                    break
            text = self.get_text(content_node) if content_node else ""
            text = text.strip("\n")
            return ast.Constant(value=text)
        return ast.Constant(value="")

    def _resolve_hash(self, node: Node) -> ast.expr:
        keys: list[ast.expr] = []
        values: list[ast.expr] = []
        error_sym: Node | None = None
        for child in node.children:
            if child.type == "comment":
                continue
            if child.type == "ERROR":
                for sub in child.children:
                    if sub.type in ("simple_symbol", "symbol", "bare_symbol"):
                        error_sym = sub
                continue
            if child.type == "pair":
                key_node = child.child_by_field_name("key")
                val_expr = self.resolve_expression(child.child_by_field_name("value"))
                if (
                    error_sym is not None
                    and key_node is not None
                    and self.get_text(key_node).strip() == ""
                ):
                    keys.append(self.resolve_expression(error_sym))
                    values.append(val_expr)
                    error_sym = None
                else:
                    keys.append(self.resolve_expression(key_node))
                    values.append(val_expr)
        return ast.Call(
            func=ast.Name(id="Hash", ctx=ast.Load()),
            args=[ast.Dict(keys=keys, values=values)],
            keywords=[],
        )

    @staticmethod
    def _decode_escape(raw: str) -> str | int:
        """Decode a Ruby double-quoted string escape sequence.

        Returns an ``int`` (0..255) for raw byte escapes (``\\OOO`` octal) so
        consecutive byte escapes like ``"\\343\\202\\224"`` can be UTF-8 decoded,
        or a ``str`` for character escapes.
        """
        if not raw.startswith("\\") or len(raw) < 2:
            return raw
        body = raw[1:]
        simple = {
            "n": "\n",
            "r": "\r",
            "t": "\t",
            "f": "\f",
            "b": "\b",
            "a": "\a",
            "v": "\v",
            "e": "\x1b",
            "s": " ",
            "\\": "\\",
            '"': '"',
            "'": "'",
        }
        if body in simple:
            return simple[body]
        if body.startswith("x") and len(body) > 1:
            try:
                return chr(int(body[1:], 16))
            except ValueError:
                return body
        if body.isdigit():
            try:
                return int(body, 8) & 0xFF
            except ValueError:
                return body
        # Unrecognized \c in Ruby double-quoted string evaluates to c
        return body

    def _resolve_string(self, node: Node) -> ast.expr:
        parts: list[ast.expr] = []
        byte_buf: bytearray = bytearray()
        is_single_quoted = bool(node.children and node.children[0].text == b"'")

        def _flush_bytes() -> None:
            if not byte_buf:
                return
            try:
                s = byte_buf.decode("utf-8")
            except UnicodeDecodeError:
                s = byte_buf.decode("latin1")
            byte_buf.clear()
            parts.append(ast.Constant(value=s))

        for child in node.children:
            if child.type == "string_content":
                _flush_bytes()
                txt = self.get_text(child)
                if is_single_quoted:
                    # Ruby single-quoted strings unescape only \\ and \'
                    import re as _re

                    txt = _re.sub(r"\\([\\'])", r"\1", txt)
                parts.append(ast.Constant(value=txt))
            elif child.type == "escape_sequence":
                dec = self._decode_escape(self.get_text(child))
                if isinstance(dec, int):
                    byte_buf.append(dec)
                else:
                    _flush_bytes()
                    parts.append(ast.Constant(value=dec))
            elif child.type == "interpolation":
                _flush_bytes()
                if len(child.children) > 1:
                    expr_node = child.children[1]
                    parts.append(
                        ast.FormattedValue(
                            value=self.resolve_expression(expr_node), conversion=-1
                        )
                    )
        _flush_bytes()
        if not parts:
            return ast.Call(
                func=ast.Name(id="RubyString", ctx=ast.Load()),
                args=[ast.Constant(value="")],
                keywords=[],
            )
        if any(isinstance(p, ast.FormattedValue) for p in parts):
            return ast.Call(
                func=ast.Name(id="RubyString", ctx=ast.Load()),
                args=[ast.JoinedStr(values=parts)],
                keywords=[],
            )
        else:
            return ast.Call(
                func=ast.Name(id="RubyString", ctx=ast.Load()),
                args=[ast.Constant(value="".join(p.value for p in parts))],
                keywords=[],
            )

    def _resolve_chained_string(self, node: Node) -> ast.expr:
        """Adjacent string literals (``"a" "b"``) concatenate into one RubyString."""
        sub_exprs = [
            self._resolve_string(c)
            for c in node.children
            if c.type == "string"
        ]
        if not sub_exprs:
            return ast.Call(
                func=ast.Name(id="RubyString", ctx=ast.Load()),
                args=[ast.Constant(value="")],
                keywords=[],
            )
        res = sub_exprs[0]
        for s in sub_exprs[1:]:
            res = ast.BinOp(left=res, op=ast.Add(), right=s)
        return res
