# AGENTS.md

> **Documentation map:**
> - **`README.md`** — project overview, setup, structure, how it works (read first)
> - **`AGENTS.md`** (this file) — working rules for coding agents
> - **`notes.md`** — design rationale, key decisions, and progress log
> - **`.tmp/rgss/`** — official RGSS3 helpfile (authoritative Ruby/RGSS reference)

## KISS Principle (Keep It Simple, Stupid)
- Make the **smallest possible change** that fixes one concrete problem.
- One fix at a time. Test it. Then move to the next.
- Do NOT batch a swathe of changes and hope they work. Iterate.
- Prefer simple, dumb code over clever abstractions.
- If a fix is getting complicated, it's wrong. Simplify.

## Work Autonomously in Small Steps
- Don't wait to be told each fix. Pick the next concrete failure, fix it, test it, repeat.
- Drive the loop yourself: find a failing case → make a minimal fix → verify → move on.
- Keep momentum. One verified fix at a time, continuously.

## Focus on ONE File at a Time
- **Pick ONE specific failing script.** Understand its exact failure. Patch just that. Test it. Move to the next.
- Do NOT make broad transpiler changes that ripple across many scripts at once. A change that fixes 6 scripts but breaks 4 others is NOT progress — it's churn.
- When you change the transpiler, the change must be scoped to the one script you're fixing. Verify that script passes AND that the total failure count did not go up.
- If a transpiler change causes regressions elsewhere, it's too broad. Narrow it or revert it.
- Workflow: `grep` the one failing script's error → read that script's `.rb` and `.py` → find the minimal transpiler/engine fix for THAT script → re-run `main.py` → confirm count dropped and no new regressions → next script.

## Test-Driven Iteration
- **Always test by running Python on real Ruby code.** Don't reason about whether output is correct — verify it.
- Use `debug_ts.py` to inspect tree-sitter AST for any Ruby snippet:
  ```
  echo 'ruby code here' | .venv/Scripts/python.exe debug_ts.py
  ```
- Use the transpiler directly to test a single snippet:
  ```
  .venv/Scripts/python.exe -c "from engine.transpiler import SnakeOilTranspiler; print(SnakeOilTranspiler().compile_file('ttest.rb'))"
  ```
- After each transpiler change, re-transpile all scripts (`python -m engine.transpiler`) then re-run `main.py` and count failures:
  ```
  timeout 60 .venv/Scripts/python.exe main.py 2>&1 | grep -E "^(Failed to execute|CRITICAL)" | wc -l
  ```
- **Small steps that work > big changes that might work.** Verify each step before moving on.

## Isolate and Test-Compile
- When a script fails, **isolate the problematic Ruby construct** into a tiny `ttest.rb` file and compile it on its own. This confirms the exact transpiler behavior for that one construct without the noise of a 500-line script.
  ```
  # write the minimal Ruby that reproduces the issue
  .venv/Scripts/python.exe -c "from engine.transpiler import SnakeOilTranspiler; print(SnakeOilTranspiler().compile_file('ttest.rb'))"
  ```
- Then run the transpiled Python in isolation to confirm it executes correctly:
  ```
  .venv/Scripts/python.exe -c "exec(open('ttest.py').read())"   # or paste the output
  ```
- Only once the isolated case works, re-transpile everything and re-run `main.py` to check for regressions.
- Isolating is how you tell a transpiler bug from an engine bug from a script-specific edge case. Don't debug inside a 500-line transpiled file if you can reproduce it in 5 lines.

## When Unsure About Ruby Semantics
- **The official RGSS3 helpfile is extracted locally at `.tmp/rgss/` — READ IT FIRST.** It is the authoritative reference for this project (RPG Maker VX Ace, RGSS3 = Ruby 1.9). Prefer it over web search: it's faster, offline, and exactly matches what the scripts target.
- **File layout** (all under `.tmp/rgss/`):
  - `index.html` — manual table of contents (start here to navigate)
  - `syntax00.html`–`syntax07.html` — Ruby syntax: expressions, variables/constants, literals, operators, control structures, method calls, class/method defs
  - `s_functions.html` — built-in functions: `block_given?`, `catch`/`throw`, `loop`, `p`/`print`/`puts`/`printf`/`sprintf`, `rand`/`srand`, `raise`, `open`, `eval`
  - `s_variables.html` — special globals: `$~`, `$&`, `$1`–`$9`, `$!`, `$DEBUG`
  - `sc_*.html` — Ruby stdlib classes: `sc_array.html`, `sc_hash.html`, `sc_string.html`, `sc_integer.html`, `sc_float.html`, `sc_numeric.html`, `sc_object.html`, `sc_module.html`, `sc_class.html`, `sc_regexp.html`, `sc_matchdata.html`, `sc_range.html`, `sc_proc.html`, `sc_io.html`, `sc_file.html`, `sc_time.html`, etc.
  - `sm_*.html` — Ruby modules: `sm_enumerable.html`, `sm_comparable.html`, `sm_kernel.html`, `sm_math.html`, `sm_marshal.html`, `sm_gc.html`, `sm_errno.html`
  - `g_functions.html` — RGSS built-in functions (`load_data`, `save_data`, `msgbox`, `rgss_main`, etc.)
  - `gc_*.html` — RGSS classes: `gc_bitmap.html`, `gc_color.html`, `gc_font.html`, `gc_sprite.html`, `gc_plane.html`, `gc_rect.html`, `gc_table.html`, `gc_tilemap.html`, `gc_tone.html`, `gc_viewport.html`, `gc_window.html`
  - `gm_*.html` — RGSS modules: `gm_audio.html`, `gm_graphics.html`, `gm_input.html`, `gm_rpg.html`
  - `gc_rpg_*.html` — full `RPG::*` data-structure hierarchy (Actor, Class, Skill, Item, Weapon, Armor, Enemy, State, Troop, Animation, Tileset, CommonEvent, System, Map, Event, MoveRoute, etc.)
  - `appendix01.html` — regular expression reference; `appendix02.html` — sprintf format spec
- **How to read it:** the HTML is simple definition-list markup. Use `read` on the file directly, or grep: `rg -i "method_name" .tmp/rgss/sc_array.html`. Each entry lists signature, return value, and edge cases.
- **HARD RULE: target Ruby <= 1.9 semantics.** RGSS3 runs on Ruby 1.9, and the manual notes it's "basically based on Ruby 1.8". Do NOT use modern Ruby (2.x/3.x) behavior. When reimplementing a method or writing a transpiler rule, verify against the 1.8/1.9 docs in `.tmp/rgss/`, not against current ruby-doc.org. Watch for: `String#each` still exists (iterates lines), `String#each_byte`/`each_char` exist, block-local scoping differences, `Symbol#to_proc` availability, hash ordering is insertion-order (1.9) but don't rely on it for 1.8, `Array#choice` vs `sample`, no keyword arguments, no lazy enumerators, `{}` blocks only with `do`/`{` (not stabby lambda `->`), etc.
- **If the helpfile doesn't cover it**, fall back to the `search` and `fetch` skills against ruby-doc.org / docs.ruby-lang.org (pin to 1.9-era behavior where possible).
- Don't guess Ruby behavior from memory — verify it. This matters for: method return values, block semantics, `Enumerable` mixins, `Array`/`Hash`/`String` methods, metaprogramming, operator precedence, special variables, etc.
- A 30-second lookup beats a wrong transpiler rule that silently corrupts output.

## Off-Limits
- **Do not list the `unpacked_game/` directory** (it contains a lot of files).
  You **may** access or check for existence of specific files inside it
  (e.g. `os.path.isfile('unpacked_game/Data/Actors.rvdata2')`). The engine
  loads game data (`.rvdata2` Marshal files) from `unpacked_game/Data/` at
  runtime.

## Reimplementing Ruby Classes
- It's fine (often necessary) to fully reimplement Ruby built-in classes as Python subclasses of the closest Python type.
- Pattern: `class RubyArray(list)`, `class RubyHash(dict)`, etc. — subclass the Python builtin, add the Ruby methods on top.
- This is preferred over transpiler hacks when a Ruby construct has no clean Python equivalent (e.g. `Array.new(n){|i|...}`, `unshift`, `each`, auto-extending assignment, `<<`).
- Keep these in `engine/ruby/` (pure Ruby stdlib) or `engine/rgss/` (RGSS engine shims). The transpiler should route to them, not inline the semantics.
- A method on the subclass beats a special case in the transpiler every time.

### Python Operator Overloading
- **Use Python's dunder operators to map Ruby operators.** This is the cleanest way to handle Ruby's `&`, `|`, `+`, `-`, `<<`, `*`, `<=>`, etc.
- `Array#&` (intersection) → `__and__`, `Array#|` (union) → `__or__`, `Array#+` → `__add__`, `Array#-` → `__sub__`, `Array#<<` → `__lshift__`, `Array#*` → `__mul__`.
- This only works if the receiver is an instance of the Ruby subclass — so array/hash literals should produce subclass instances, not plain `list`/`dict`.

### Map Core Ruby → Core Python Where Possible
- When a Ruby method has a direct Python builtin equivalent, route it in the transpiler rather than adding a method to a subclass. Examples: `size`/`length` → `len()`, `is_a?` → `isinstance()`, `nil?` → `is None`.
- This keeps the subclass lean and produces idiomatic Python.

### A Base Ruby Mixin
- Consider a base mixin (e.g. `RubyObject`) providing methods every Ruby object has: `to_s`, `inspect`, `is_a?`, `nil?`, `instance_of?`, `respond_to?`, `class` name, etc.
- Ruby classes that don't subclass a Python builtin can inherit from it. For builtin-subclassing classes (`Array(list)`, `Hash(dict)`), add the same methods directly since Python forbids mixing a mixin into a builtin subclass cleanly.
- Don't build this upfront — grow it method-by-method as scripts actually need each method.

### RubyString(str)
- `class RubyString(str)` in `engine/ruby/string.py` — string literals produce `RubyString(...)` instances via the transpiler, so Ruby string methods (`to_i`, `to_f`, `gsub`, `sub`, `scan`, `index`, `slice`, `split`, `chars`, `upcase`, `downcase`, `strip`, `chomp`, `delete`, `tr`, `reverse`, `empty?`, `include?`, `replace`, `insert`, `each_line`, `match`, etc.) live as real methods.
- Operators (`__add__`, `__mul__`, `__lshift__`, `__mod__`) return `RubyString` so chains preserve the type.
- **Verify Ruby semantics against the docs** — they differ from Python: `to_i` parses leading numeric and ignores trailing junk (Python `int()` raises); `index` returns `nil` not `-1`; `delete` is a character-set operation not substring; `slice` returns `nil` out of bounds (not IndexError); `tr` is character translation with ranges.
- Custom `def empty?` / `def include?` in scripts override these naturally (method-call dispatch, not operator shortcuts).

### Hash Returns nil for Missing Keys
- Ruby `Hash` returns `nil` (not raises) for missing keys by default. `class Hash(dict)` implements `__missing__` to return `None`. This is a core semantic many scripts depend on (`h[:maybe_missing] != nil`).

### Struct.new
- `Struct(*fields)` in `engine/ruby/metaprogramming.py` returns a class with read/write accessors. Members are stored in `_data`; `__getattr__` returns a zero-arg callable yielding the value (so `info.params()` works — the transpiler always adds `()` to method calls), and `__setattr__` stores the value.

### next / break in Blocks
- Ruby `next` in a block skips to the next iteration; `break` exits. Blocks compile to nested functions, so `continue`/`break` don't work. Use exceptions: `NextFromBlock` (caught → continue) and `BreakFromBlock` (caught → stop). Both in `engine/core/block_iter.py`, exposed in `main.py`. Every `each` implementation must catch both.

### Scoped Module/Class Definitions
- `module A::B` (scope_resolution name) must produce a nested class inside a reopen of A: `_base_A = globals().get('A', object); class A(_base_A): _base_B = getattr(_base_A, 'B', object); class B(_base_B): <body>`. This makes `A::B` references (→ `A.B`) work, matching nested `module A; module B`.

### _classmethod (Callable classmethod)
- Ruby `def self.m` defines a class method callable bare at class body level (`RESULT = helper(5)`). Python `classmethod` objects aren't callable. `class _classmethod(classmethod)` adds `__call__` that builds a `cls` namespace from the caller's locals (`sys._getframe(1).f_locals`) and invokes `__func__`. Normal `ClassName.method()` calls use the descriptor protocol unaffected.

### Binary Expression Statements
- A `binary` node at statement level (e.g. `Foo::TABLE << {...}`) needs `visit_binary` to wrap `resolve_expression` in `ast.Expr`. Without it, `visit_default` decomposes the binary into its children (dropping the operator and RHS).

## Environment
- Python: `.venv/Scripts/python.exe` (Python 3.14)
- Transpiler: `engine/transpiler/` package (run batch: `python -m engine.transpiler`)
- Ruby scripts: `scripts/*.rb` (~391 files)
- Transpiled output: `game_data/*.py`
- Entry point: `main.py`
- See `README.md` for full project structure and setup; see `notes.md` for the
  design rationale behind each engine package and the progress log.

## Python 3.14 Quirks
- **`except ExcA, ExcB:` is valid syntax** in Python 3.14. It means "catch either
  `ExcA` or `ExcB`" (equivalent to `except (ExcA, ExcB):`). This is NOT the old
  Python 2 `except Exc, e:` binding syntax — there's no name binding. Don't
  "fix" `except ValueError, TypeError:` to `except (ValueError, TypeError):`;
  both compile and run identically on 3.14. (Still, prefer the tuple form for
  readability and cross-version safety.)
