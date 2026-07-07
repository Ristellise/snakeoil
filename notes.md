# SnakeOil — Design Notes & Progress Log

This file captures the design rationale, key decisions, and progress history
for the SnakeOil RGSS-to-Python runtime. It is the "why" companion to
`AGENTS.md` (the "how") and `README.md` (the "what").

---

## 1. Goal

Take a pile of RPG Maker VX Ace Ruby scripts (`scripts/*.rb`, ~391 files) plus
the unpacked game data (`unpacked_game/Data/*.rvdata2` Marshal files) and run
the actual game in pure Python — no Ruby interpreter, no RPG Maker runtime,
no Windows DLLs.

## 2. Architecture Overview

```
scripts/*.rb  ──[tree-sitter]──▶  AST  ──[transpiler]──▶  game_data/*.py
                                                                  │
                                                                  ▼
unpacked_game/Data/*.rvdata2 ──[rubymarshal]──▶ rubyfied objects ─┤
                                                                  │
                            main.py  ◀────────────────────────────┘
                              │  loads all .py into one shared namespace
                              │  last script calls rgss_main(SceneManager.run)
                              ▼
                          engine/core/  (PySDL2: window, graphics, input, audio)
```

### The four engine packages

| Package | Responsibility | Ruby equivalent |
|---------|---------------|-----------------|
| `engine/transpiler/` | Ruby → Python source compiler | (none — build tool) |
| `engine/ruby/` | Ruby stdlib reimplementation | `Array`, `Hash`, `String`, `Struct`, `Kernel` |
| `engine/rgss/` | RGSS engine shims | `load_data`, `RPG::*`, `Audio`, `File`, `Dir` |
| `engine/core/` | PySDL2 rendering/input/window | `Graphics`, `Input`, `Sprite`, `Bitmap`, `Font` |

The split between `engine/ruby/` (pure Ruby stdlib, no rendering) and
`engine/rgss/` (RGSS-specific shims) keeps the Ruby reimplementation reusable
and testable in isolation.

## 3. Key Design Decisions

### 3.1 Ruby built-ins as Python subclasses

Ruby's `Array`, `Hash`, `String` are reimplemented as Python subclasses of the
closest builtin: `Array(list)`, `Hash(dict)`, `RubyString(str)`. Ruby methods
are added on top. This is preferred over transpiler hacks because:

- A method on the subclass is one definition; a transpiler special case is a
  rule that can break other scripts.
- Python operator overloading maps Ruby operators cleanly:
  `Array#&` → `__and__`, `Array#|` → `__or__`, `Array#<<` → `__lshift__`, etc.
- Literals produce subclass instances (the transpiler emits `Array([...])`
  and `Hash({...})`), so operators preserve the type through chains.

### 3.2 `@var` → `self._var` (underscore prefix)

Ruby instance variables (`@hp`, `@name`) are transpiled to `self._hp`,
`self._name`. The underscore prefix separates them from methods in Python's
attribute namespace. `RubyObject.__getattr__` returns `None` (Ruby `nil`) for
unset `_`-prefixed attrs, matching Ruby's "unset instance variable is nil"
semantic.

This was a major change that fixed a class of "attribute has no setter" /
"property has no setter" crashes: previously `@var` and a method `var` could
collide in Python's namespace.

### 3.3 `attr_accessor` / `attr_reader` / `attr_writer` as real properties

Ruby's `attr_accessor :hp` generates a getter and setter. The transpiler emits
`obj.hp()` for reads (it always adds `()` to method calls) and `obj.hp = x`
for writes. To support both:

- `attr_*` installs a real Python `property` descriptor via
  `sys._getframe(2).f_locals` (the calling class's namespace).
- The property reads/writes `self.__dict__['_hp']` (underscore prefix).
- All three forms (`reader`, `writer`, `accessor`) create read/write properties
  because the transpiler routes `@var = x` to `self._var = x` regardless.

### 3.4 `next` / `break` in blocks

Ruby blocks compile to nested Python functions, so `continue`/`break` don't
work (they'd affect the wrong scope). Instead:

- `next` → `raise NextFromBlock` (caught by the iterator → continue)
- `break` → `raise BreakFromBlock` (caught by the iterator → stop)

Both exceptions live in `engine/core/block_iter.py` and are exposed in
`main.py`'s namespace. **Every `each` implementation must catch both.**

### 3.5 Marshal data "rubyfication"

`load_data` uses `rubymarshal` to read `.rvdata2` files, then runs `_rubyfy()`
which recursively converts:

- `list` → `Array`
- `dict` → `Hash`
- `str` → `RubyString`
- `rubymarshal.classes.RubyString` (a bytes wrapper) → our `RubyString`
- `RubyObject` instances have their `.attributes` values rubyfied in place

This gives loaded game data all Ruby methods, so `$data_system.title1_name.empty?`
works on a Marshal-loaded string.

`RubyObject.__getattr__` is monkey-patched (in `engine/rgss/functions.py`) to:
- Look up `@name` / `name` in `.attributes`
- Wrap non-callable values in callable wrappers (so `obj.name()` works — the
  transpiler always adds `()`)
- Return `_CallableNone` / `_CallableBool` proxies for non-subclassable types

### 3.6 `RubyObject` base class

All transpiled Ruby classes/modules inherit from `RubyObject` (not `object`).
`RubyObject.__getattr__` returns `None` for `_`-prefixed unset attrs (Ruby nil
semantics for instance variables) and raises `AttributeError` for others.

### 3.7 Crash, don't spin

`rgss_main` logs the error via `crash_log.py` and raises `SystemExit(1)`. There
is no `while True: Graphics.update()` loop in `main()`. The engine exits with
code 1 on crash, code 0 on normal completion.

`crash_log.py` captures full tracebacks **and** local variables from each
stack frame. For transpiled frames (`<string>` or `game_data/*`), it filters
out engine plumbing (modules, functions, `_base_*` classes) and keeps game
data values, truncated to 200 chars.

`load_scripts` uses `compile(code, filepath, "exec")` so tracebacks show real
filenames (`game_data\006_SceneManager.py:11`) instead of `<string>:11`.

### 3.8 Two-pass transpilation (prescan)

Cross-file class constant resolution requires knowing all class constants
before generating output. The transpiler runs two passes:

1. **Prescan** — `compile_file` on all files (output discarded) to populate
   `_class_constants` table.
2. **Generate** — `compile_file` again, now with full constant table, writing
   output.

This fixes cases like `RGSSLAB_033_01` defined in script 238 but used in 237.

### 3.9 Transpiler mixin composition

`SnakeOilTranspiler` is composed of three mixins:

- `SnakeOilTranspilerBase` (`_base.py`) — state and infrastructure
- `_StatementVisitors` (`_statements.py`) — `visit_*` methods for statements
- `_ExpressionResolver` (`_expressions.py`) — `resolve_expression` for expressions

Cross-mixin calls resolve on `self` at runtime. This keeps the 1200+ line
transpiler split into focused files without circular imports.

### 3.10 Core Ruby → core Python routing

When a Ruby method has a direct Python builtin equivalent, the transpiler
routes to it rather than adding a method to a subclass:

- `size` / `length` → `len()`
- `to_s` → `str()`
- `is_a?` / `kind_of?` / `instance_of?` → `isinstance()`
- `nil?` → `is None`
- `empty?` (explicit receiver) → `not recv`
- `has_key?` / `key?` / `member?` → `arg in recv`

This keeps subclasses lean. Custom `def empty?` / `def include?` in scripts
override naturally (method-call dispatch, not operator shortcuts).

**Caveat:** `.size` routing to `len()` is universal for sequences but breaks
`Font#size` (font size, not length). `Font` works around this by implementing
`__len__` to return the font size.

## 4. Ruby Semantics Verification

**HARD RULE: target Ruby <= 1.9 semantics.** RGSS3 runs on Ruby 1.9, and the
manual notes it's "basically based on Ruby 1.8". Do NOT use modern Ruby
(2.x/3.x) behavior.

The official RGSS3 helpfile is extracted locally at `.tmp/rgss/`. It is the
authoritative reference. Always check it before writing a transpiler rule or
reimplementing a method. Key gotchas:

- `String#each` still exists (iterates lines)
- `String#to_i` parses leading numeric and ignores trailing junk (Python
  `int()` raises)
- `String#index` returns `nil` not `-1`
- `String#delete` is a character-set operation, not substring
- `String#slice` returns `nil` out of bounds (not `IndexError`)
- `Hash` returns `nil` for missing keys (not raises) — `__missing__` → `None`
- No keyword arguments, no lazy enumerators, no stabby lambda `->`
- `Array#choice` vs `sample` (1.8 vs 1.9)

## 5. Progress Log

### Phase 1: Script Loading (DONE)

Goal: all 391 scripts load with 0 failures.

**Failure count progression:** 106 → 83 → 78 → 76 → 70 → 71 → 74 → 73 → 71 →
69 → 67 → 66 → 64 → 52 → 46 → 40 → 37 → 35 → 33 → 32 → 31 → 30 → 27 → 24 →
23 → 20 → 16 → 14 → 12 → 10 → 9 → 8 → 3 → 1 → **0**

Over 66 transpiler and engine fixes, including:

- Special globals (`$~`, `$&`, `$1`–`$9`), `||=`/`&&=`, multiple assignment
- `rescue` modifier, `%w()`/`%i()` arrays, heredocs, local scope tracking
- Array/Hash/RubyString reimplementation as Python subclasses
- `@var` → `self._var` underscore prefix (separates ivars from methods)
- `attr_accessor`/`attr_reader`/`attr_writer` as real properties
- `RubyObject` base class with nil-semantics `__getattr__`
- `Struct.new`, `_classmethod` (callable classmethod), scoped module defs
- `instance_eval`/`class_eval`/`module_eval` block inlining
- `next`/`break` in blocks via `NextFromBlock`/`BreakFromBlock`
- Two-pass transpilation (prescan) for cross-file constant resolution
- `load_data` with `_rubyfy` Marshal data conversion
- Crash logging with frame locals; `compile()` with filename for real tracebacks
- `rgss_main` crashes properly (exit 1, no spin)

### Phase 2: Runtime Execution (IN PROGRESS)

Goal: the game actually runs — window opens, title scene renders, input works.

Engine modularization complete:

- `engine/core.py` (monolith) → `engine/core/` package (7 files)
- `engine/rgss_lib.py` (monolith) → `engine/ruby/` + `engine/rgss/` packages
- `engine/transpiler.py` (monolith) → `engine/transpiler/` package (5 files)
- All files have type annotations, docstrings, inline comments
- `ruff check` and `ruff format --check` pass clean

Runtime implementations added:

- **`Font` class** (`engine/core/font.py`) — SDL2_ttf text rendering, all
  RGSS3 properties (`name`, `size`, `bold`, `italic`, `outline`, `shadow`,
  `color`, `out_color`), class defaults, `Font.exist?`, font file resolution
- **`Bitmap#draw_text` / `text_size`** — text rendering via SDL2_ttf, supports
  rect and (x,y,w,h) call forms, alignment (left/center/right)
- **`Input`** — rewritten to use RGSS3 symbols (`:C`, `:B`, `:DOWN`) instead
  of int constants; `press?`/`trigger?`/`repeat?`/`dir4`/`dir8`; auto-repeat
- **`Graphics`** — `fadeout`/`fadein`/`snap_to_bitmap`/`play_movie`/`test?`;
  metaclass makes `frame_count`/`frame_rate`/`brightness` callable+assignable
- **`File`** — full path utilities (`basename`, `dirname`, `extname`,
  `expand_path`, `join`, `mtime`, `delete`) per Ruby 1.9 manual
- **`Dir`** — `entries`/`glob` mock

Current runtime error progression (most recent):

- `'int' object is not callable` → `'Array' object has no attribute 'push'` →
  `'Game_Temp' object has no attribute 'pre_cache_damage'` →
  `property has no setter` → `name 'RGSSLAB_033_01' is not defined` →
  `'function' object has no attribute 'instance_of_is'` →
  `'NoneType' object has no attribute 'instance_of_is'` →
  `'bool' object is not callable` → `name 'Dir' is not defined` →
  `type object 'File' has no attribute 'basename'` →
  `'str' object has no attribute 'empty_is'` →
  `'Bitmap' object is not callable` (current)

The game now reaches `Scene_Title.create_background` — the title scene is
starting to render.

### Phase 3: Full Game (TODO)

- Real save/load File I/O (currently mocked)
- Real Audio playback (currently mocked)
- Tilemap rendering
- Full Window class (RGSS window skin rendering)
- Battle scene
- Map event interpretation

## 6. Environment

- **Python:** `.venv/Scripts/python.exe` (Python 3.14.0)
- **Package manager:** uv
- **Run:** `timeout 5 .venv/Scripts/python.exe -u main.py`
- **Transpile:** `.venv/Scripts/python.exe -m engine.transpiler`
- **OS:** Windows (paths use `.venv/Scripts/`; on Unix use `.venv/bin/`)

### Python 3.14 quirk

`except ExcA, ExcB:` is valid syntax in Python 3.14 — it means "catch either
`ExcA` or `ExcB`" (equivalent to `except (ExcA, ExcB):`). This is NOT the old
Python 2 `except Exc, e:` binding syntax. Don't "fix" it; both compile and run
identically on 3.14. (Prefer the tuple form for readability/cross-version
safety.)

## 7. Off-Limits

- **Do not list the `unpacked_game/` directory** — it contains too many files.
  You MAY access or check for existence of specific files inside it
  (e.g. `os.path.isfile('unpacked_game/Data/Actors.rvdata2')`). The engine
  loads game data (`.rvdata2` Marshal files) from `unpacked_game/Data/` at
  runtime.
- **Win32API calls must be mocked** — never use real `ctypes` to call Windows
  DLLs. `engine/win32.py` is a mock that returns benign values.
