# AGENTS.md

> **Documentation map:**
> - **`README.md`** — project overview, setup, and usage (read first)
> - **`AGENTS.md`** (this file) — working principles and engineering practices for coding agents
> - **`.tmp/rgss/`** — official RGSS3 helpfile (authoritative Ruby 1.9 / RGSS3 reference)

## Keep Changes Simple and Incremental (KISS)
- Make the **smallest, most direct change** that solves one concrete problem.
- Apply **one fix at a time**, test it immediately, confirm it works, and then move to the next.
- Favor straightforward, explicit Python over clever abstractions.
- When a fix starts feeling complicated, step back and find the simpler path.

### Execute Refactors Directly and Mechanically
- When the user asks for a refactor (splitting a file, extracting functions, moving modules into a package), **perform the mechanical work immediately**.
- Treat refactoring as direct code movement: pick the natural grouping, create one file at a time, move the code, run the verification loop, and continue to the next file.
- Keep explanations brief (1–3 lines) and let the code speak for itself.
- Check function purity in seconds: if a function operates without `self`, extract it as a standalone function; if it reads or mutates `self`, keep it as a method.
- Bias toward action: ship the first extracted file, verify it passes, and let the user steer if they want a different grouping.

## Pause and Align at Architectural Forks
- Whenever you encounter genuine ambiguity or a design fork, **pause immediately before writing speculative analysis or code**. State the fork in one or two sentences, share your recommended lean with a one-line rationale, and wait for the user's steer.
- **Always pause and ask first on these architectural triggers:**
  - Changing a **core engine class** (`RubyString`, `Array`, `Hash`, `RubyObject`) or its base type / inheritance model.
  - Choosing between **two plausible design options** ("Option A vs Option B") where both have real trade-offs.
  - Modifying a **shared contract** that ripples across many files (transpiler output format, namespace injection, `__getattr__` / `_make_callable` dispatch semantics).
  - Introducing or modifying a **security or trust boundary** (`eval`, `exec`, filesystem writes, untrusted `load_data`).
- **Proceed autonomously on clear, verifiable work:**
  - Reading files, running diagnostic tools, checking `.tmp/rgss/`, and grepping for usage across `scripts/`.
  - Reproducing a bug in an isolated snippet to confirm the exact root cause.
  - Picking the next concrete failure and fixing it with a minimal, well-scoped change when one approach is clearly right.

## Work Autonomously One Script at a Time
- Drive the improvement loop continuously: pick one concrete failing case → understand its exact cause → make a minimal scoped fix → verify → move to the next.
- Scope every transpiler or engine change to the specific construct you are fixing.
- Verify that the target script/test passes **and** that the overall failure count across all scripts and conformance tests monotonically improves.
- If a change introduces regressions in other scripts, narrow the condition or revert and take a more targeted approach.

## Isolate and Verify Every Fix (Test-Driven Iteration)
- **Verify behavior by running Python on real transpiled Ruby code.**
- Reproduce failures in a small isolated snippet or a test case in `tools/misc_test.py` so you can inspect the exact AST and emitted Python without the noise of a 500-line script:
  1. Compile an isolated snippet:
     ```bash
     .venv/bin/python -c "from engine.transpiler import SnakeOilTranspiler; print(SnakeOilTranspiler().compile_source(b'a = [1,2,3].map { |x| x * 2 }'))"
     ```
  2. Execute the transpiled snippet in isolation to confirm runtime semantics.
- After the isolated case passes, run the verification checks:
  ```bash
  .venv/bin/python main.py --transpile-only --rebuild
  .venv/bin/python tools/conformance.py
  .venv/bin/python tools/misc_test.py
  .venv/bin/python tools/fiber_test.py
  .venv/bin/python tools/marshal_test.py
  ```
- **Verify rendering visually with screenshots:** Capture screenshots during TAS runs (`screenshot <path.png>` in TAS scripts) and inspect the rendered PNGs with `read` to confirm backgrounds, sprites, windows, cursors, and text actually draw as expected.

## Verify Ruby 1.9 & RGSS3 Semantics First
- **Read the local RGSS3 helpfile at `.tmp/rgss/` first.** It is fast, offline, and authoritative for RPG Maker VX Ace (RGSS3 = Ruby 1.9 with 1.8 compatibility).
- **Reference layout under `.tmp/rgss/`:**
  - `index.html` — table of contents
  - `syntax00.html`–`syntax07.html` — Ruby syntax (expressions, variables/constants, literals, operators, control flow, method calls, class/method defs)
  - `s_functions.html` — Kernel built-ins (`block_given?`, `catch`/`throw`, `loop`, `p`/`print`/`puts`/`printf`/`sprintf`, `rand`/`srand`, `raise`, `open`, `eval`)
  - `s_variables.html` — special globals (`$~`, `$&`, `$1`–`$9`, `$!`, `$DEBUG`)
  - `sc_*.html` — Ruby stdlib classes (`sc_array.html`, `sc_hash.html`, `sc_string.html`, `sc_integer.html`, `sc_float.html`, `sc_numeric.html`, `sc_object.html`, `sc_module.html`, `sc_class.html`, `sc_regexp.html`, `sc_matchdata.html`, `sc_range.html`, `sc_proc.html`, `sc_io.html`, `sc_file.html`, `sc_time.html`, etc.)
  - `sm_*.html` — Ruby modules (`sm_enumerable.html`, `sm_comparable.html`, `sm_kernel.html`, `sm_math.html`, `sm_marshal.html`, `sm_gc.html`, `sm_errno.html`)
  - `g_functions.html` — RGSS functions (`load_data`, `save_data`, `msgbox`, `rgss_main`, `rgss_stop`)
  - `gc_*.html` — RGSS classes (`gc_bitmap.html`, `gc_color.html`, `gc_font.html`, `gc_sprite.html`, `gc_plane.html`, `gc_rect.html`, `gc_table.html`, `gc_tilemap.html`, `gc_tone.html`, `gc_viewport.html`, `gc_window.html`)
  - `gm_*.html` — RGSS modules (`gm_audio.html`, `gm_graphics.html`, `gm_input.html`, `gm_rpg.html`)
  - `gc_rpg_*.html` — `RPG::*` data-structure hierarchy (`Actor`, `Class`, `Skill`, `Item`, `Weapon`, `Armor`, `Enemy`, `State`, `Troop`, `Animation`, `Tileset`, `CommonEvent`, `System`, `Map`, `Event`, `MoveRoute`, etc.)
  - `appendix01.html` — regular expressions; `appendix02.html` — `sprintf` format specifiers
- **Target Ruby 1.8 / 1.9 behavior exclusively:**
  - `String#each` exists and iterates lines; `String#each_byte` and `String#each_char` exist.
  - `String#to_i` and `String#to_f` parse leading numeric characters and ignore trailing junk (`"42abc".to_i == 42`).
  - `String#index` returns `nil` (`None`) when not found; `String#slice` returns `nil` out of bounds; `String#delete` and `String#tr` operate on character sets and ranges.
  - `Hash` returns `nil` (`None`) for missing keys via `__missing__`.
  - Blocks use `do ... end` or `{ ... }` (no modern keyword args or lazy enumerators).

## Access Game Assets Directly by Path
- Check or load specific files inside `unpacked_game/` or `tests/` by path (e.g., via `engine.rgss.archive` or `os.path.isfile(...)`) rather than listing large asset directories.

## Engine & Stdlib Design Patterns

### Implement Ruby Built-ins as Python Subclasses
- Implement Ruby standard types by subclassing the closest Python built-in (`class Array(list)`, `class Hash(dict)`, `class RubyString(str)`) in `engine/ruby/`, and place RGSS classes in `engine/rgss/` and `engine/core/`.
- Prefer adding a method on the Ruby/RGSS class over adding special cases to the transpiler.
- Ensure operators (`__add__`, `__sub__`, `__and__`, `__or__`, `__lshift__`, `__mul__`, `__mod__`) return the Ruby subclass so method chains preserve their type.

### Use Base Names with Automatic `?` / `!` Suffix Remapping
- The transpiler converts `foo?` → `foo_is` and `foo!` → `foo_bang`.
- Define the base method `def foo(self)` on the class and let `_remap_bang_is` (in `engine/ruby/metaprogramming.py` for instances, `RubyClassMeta` for classes) automatically resolve `foo_is` and `foo_bang` to `foo`.
- Define an explicit `foo_is` or `foo_bang` method only when both forms coexist on the same class with distinct semantics (such as `Window#open_is`/`close_is` vs `open`/`close`, `RubyString#match_is` vs `match`, or in-place mutating `sort_bang`/`uniq_bang`/`reject_bang` vs copy-returning `sort`/`uniq`/`reject`).
- Give new Ruby classes `metaclass=RubyClassMeta` and fall back to `_remap_bang_is` in `__getattr__`.

### Route Universal Operations Cleanly
- Route operations that map directly to Python (`size`/`length` → `len()`, `is_a?` → `isinstance()`, `nil?` → `is None`) or shared type-dispatch helpers (`_to_i`, `_to_f`, `_to_s`, `_ruby_div`, `_cmp`) through `engine/transpiler/expressions/routes/` and `engine/ruby/functions.py`.
- Grow `RubyObject` (and mirror on builtin subclasses) method-by-method as scripts require (`to_s`, `inspect`, `is_a?`, `nil?`, `instance_of?`, `respond_to?`, `class_`, `__call__`).

### Handle Block Control Flow via Exceptions
- Ruby blocks compile to nested Python functions. Use `NextFromBlock`, `BreakFromBlock`, and `ReturnFromBlock` (in `engine/core/block_iter.py`) so `next` skips an iteration, `break` exits the iterator, and `return` unwinds past the iterator to the enclosing method.
- Ensure every block-taking iterator catches `NextFromBlock` and `BreakFromBlock` while allowing `ReturnFromBlock` to propagate to the method boundary.

### Preserve Scoped Definitions, Reopening, and Callable Classmethods
- Emit flat mangled class names (`A__B`) with `_reopen_class` and `_register_scoped` for `module A::B` / `class A::B < C` so both superclass lookup and `A.B` attribute access resolve cleanly.
- Decorate singleton methods (`def self.m`) with `@_classmethod` so they can be called both as `ClassName.m()` and bare inside a class body.
- Wrap statement-level binary expressions (`visit_binary`) in `ast.Expr(self.resolve_expression(node))` so operator expressions like `TABLE << {...}` execute in full.

## Environment
- **Python (Linux):** `.venv/bin/python` (Python 3.14, managed via `uv sync`)
- **Entry point & CLI:** `.venv/bin/python main.py [game_path] [--rebuild] [--transpile-only] [--tas [script.txt]] [--load-state crash_state.bin]`
- **Python 3.14 syntax:** `except ExcA, ExcB:` is valid PEP 758 syntax in Python 3.14 (equivalent to `except (ExcA, ExcB):`); prefer the parenthesized tuple form when writing new code for clarity.
