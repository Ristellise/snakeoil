# 🐍 SnakeOil

**"Just run it in Python."**

SnakeOil is an RGSS (Ruby Game Scripting System) runtime written entirely in
Python. It transpiles RPG Maker VX Ace (RGSS3 / Ruby 1.9) scripts into Python
on the fly and executes them using a custom PySDL2 engine shim — no Ruby
interpreter, no RPG Maker runtime, no Windows DLLs required.

The goal is to take a pile of `.rb` game scripts plus the unpacked game data
(`.rvdata2` Marshal files) and run the actual game in pure Python.

## 🚀 Getting Started

### Prerequisites

- **Python 3.14+** (uses 3.14 syntax features)
- **[uv](https://docs.astral.sh/uv/)** package manager (recommended) or plain `pip`

### Install

```bash
git clone <this-repo>
cd SnakeOil
uv sync          # creates .venv and installs deps from pyproject.toml
```

Dependencies (see `pyproject.toml`):

| Package | Purpose |
|---------|---------|
| `pysdl2` + `pysdl2-dll` | Windowing, rendering, input, audio |
| `tree-sitter` + `tree-sitter-ruby` | Parsing Ruby source into an AST |
| `rubymarshal` | Loading `.rvdata2` / `.rxdata` Marshal data files |

### Run

```bash
# 1. Transpile all Ruby scripts in scripts/ → game_data/*.py
.venv/Scripts/python.exe -m engine.transpiler

# 2. Run the game
.venv/Scripts/python.exe main.py
```

On Windows the venv Python is at `.venv/Scripts/python.exe`; on Unix use
`.venv/bin/python`.

## 📂 Project Structure

```text
SnakeOil/
├── AGENTS.md              # Working rules for coding agents (READ THIS)
├── README.md              # This file
├── notes.md               # Design notes, decisions, and progress log
├── pyproject.toml         # Dependencies (uv / pip)
├── main.py                # Entry point: loads transpiled scripts, runs game
├── debug_ts.py            # Inspect tree-sitter AST for a Ruby snippet
│
├── scripts/               # ~391 Ruby (.rb) game scripts (input)
├── game_data/             # Transpiled Python (.py) output (regenerated)
├── unpacked_game/         # Game assets + Data/*.rvdata2 (DO NOT LIST)
├── .tmp/rgss/             # Extracted RGSS3 helpfile (offline Ruby/RGSS docs)
│
├── tools/
│   └── extract_scripts.py # Extract .rb scripts from a packed Scripts.rxdata
│
└── engine/
    ├── builtin.py         # Rect, Color, Tone, Table
    ├── win32.py           # Win32API mock (never real ctypes)
    ├── crash_log.py       # Crash logging with per-frame local variables
    │
    ├── core/              # PySDL2 engine: window, graphics, input, renderables
    │   ├── __init__.py    #   re-exports + Graphics.init() side effect
    │   ├── _state.py      #   SDL2 init + shared globals (window, renderer)
    │   ├── graphics.py    #   Graphics module (frame loop, fade, brightness)
    │   ├── input.py       #   Input module (symbol-keyed keyboard state)
    │   ├── font.py        #   Font class (SDL2_ttf text rendering)
    │   ├── renderables.py #   Viewport, Bitmap, Sprite, Plane, Window
    │   ├── base_classes.py#   Scene_Base, Sprite_Base, Window_Base
    │   └── block_iter.py  #   each/times/upto/downto + NextFromBlock/BreakFromBlock
    │
    ├── ruby/              # Ruby stdlib reimplementation (pure Ruby, no RGSS)
    │   ├── __init__.py    #   re-exports
    │   ├── array.py       #   Array(list) — operators, push/pop/shift, each
    │   ├── hash.py        #   Hash(dict) — __missing__→None, default block
    │   ├── string.py      #   RubyString(str) — ~40+ Ruby string methods
    │   ├── metaprogramming.py # RubyObject, _classmethod, Struct, Enumerable, etc.
    │   ├── macros.py      #   attr_*, include, alias_method, public/private
    │   ├── functions.py   #   sprintf, loop, _rescue, _aset, _augassign_attr
    │   └── _globals.py    #   GlobalVars / g ($global variable access)
    │
    ├── rgss/              # RGSS engine shims
    │   ├── __init__.py    #   re-exports
    │   ├── functions.py   #   load_data (+_rubyfy), msgbox, rgss_main, rgss_stop
    │   └── mocks.py       #   RPG, Sound, Audio, File, FileTest, Dir, Thread, Win32API
    │
    └── transpiler/        # Tree-sitter Ruby → Python compiler
        ├── __init__.py    #   SnakeOilTranspiler (mixin composition)
        ├── _base.py       #   infrastructure: walk, visit_default, helpers
        ├── _statements.py #   visit_* statement methods
        ├── _expressions.py#   resolve_expression (Ruby expr → Python expr)
        └── __main__.py    #   batch transpile (two-pass: prescan + generate)
```

## 🧠 How It Works

1. **Parse** — `tree-sitter-ruby` parses each `.rb` file into a concrete
   syntax tree.
2. **Transpile** — `SnakeOilTranspiler` walks the AST and emits Python source
   using the `ast` module. Ruby classes/modules become Python classes; Ruby
   blocks become nested functions; Ruby metaprogramming (`attr_accessor`,
   `include`, `alias`, `class_eval`) becomes Python `getattr`/`setattr`/property
   magic.
3. **Execute** — `main.py` loads all transpiled `.py` files in sorted order
   into one shared namespace. The last script calls
   `rgss_main(SceneManager.run)`, which runs the game loop.
4. **Render** — The `engine/core/` package wraps PySDL2 to provide
   `Graphics.update()` (frame loop), `Input` (keyboard), `Bitmap`/`Sprite`
   (renderables), and `Font` (SDL2_ttf text).

### Key design choices

- **Ruby built-ins are Python subclasses.** `Array(list)`, `Hash(dict)`,
  `RubyString(str)` reimplement Ruby methods on top of Python builtins. A
  method on the subclass beats a special case in the transpiler every time.
- **`@var` → `self._var`.** Ruby instance variables are stored with an
  underscore prefix to separate them from methods. `RubyObject.__getattr__`
  returns `None` (Ruby `nil`) for unset `_`-prefixed attrs.
- **`attr_accessor`/`attr_reader`/`attr_writer`** create real Python
  properties via `sys._getframe`, so `obj.prop()` (read) and `obj.prop = x`
  (write) both work.
- **`next`/`break` in blocks** use `NextFromBlock`/`BreakFromBlock` exceptions,
  caught by every `each` implementation.
- **Marshal data is "rubyfied".** `load_data` recursively converts `list`→
  `Array`, `dict`→`Hash`, `str`→`RubyString` so loaded game data has all Ruby
  methods.
- **Crash, don't spin.** `rgss_main` logs the error and raises `SystemExit(1)`.
  `crash_log.py` captures full tracebacks **and** local variables from each
  frame, filtering out engine plumbing.

See `notes.md` for the full design rationale and progress log.

## 🛠️ Development Commands

```bash
# Transpile all scripts
.venv/Scripts/python.exe -m engine.transpiler

# Run the game (timeout to avoid the window staying open)
timeout 5 .venv/Scripts/python.exe -u main.py

# Inspect the tree-sitter AST for a Ruby snippet
echo 'a = [1,2,3].map { |x| x * 2 }' | .venv/Scripts/python.exe debug_ts.py

# Compile a single file in isolation
.venv/Scripts/python.exe -c "from engine.transpiler import SnakeOilTranspiler; print(SnakeOilTranspiler().compile_file('ttest.rb'))"

# Count script-load failures
timeout 60 .venv/Scripts/python.exe main.py 2>&1 | grep -E "^(Failed to execute|CRITICAL)" | wc -l
```

## 📚 References

- **`AGENTS.md`** — Working rules for coding agents (KISS, one-file-at-a-time,
  Ruby semantics verification, etc.). **Read this before contributing.**
- **`notes.md`** — Design notes, key decisions, and progress log.
- **`.tmp/rgss/`** — The official RPG Maker VX Ace RGSS3 helpfile, extracted to
  HTML. This is the authoritative reference for Ruby 1.9 / RGSS3 semantics.
  Start at `.tmp/rgss/index.html`.

## 🧪 Testing

There is no formal test suite yet. Verification is done by running `main.py`
against the real game scripts and driving the failure count to zero. See
`AGENTS.md` for the test-driven iteration workflow.

## 📱 Android Deployment (Aspirational)

Because this is pure Python + SDL2, deployment to Android via Buildozer is
theoretically possible. Not yet implemented.

## 🤝 Contributing

**Human contributors:** Read `AGENTS.md` first — it explains why the code
looks the way it does and the constraints it must obey.

**Agent contributors:** Adhere to the KISS principle and the one-file-at-a-time
workflow in `AGENTS.md`. Do not optimize prematurely. Verify Ruby semantics
against `.tmp/rgss/` before writing transpiler rules.

---

*SnakeOil — Dept of Cursed Engineering*
