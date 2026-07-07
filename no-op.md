# No-Op / Stub Inventory

A curated list of engine methods and transpiler routes that are currently
no-ops or stubs and need real implementations for the game to actually work
at runtime. Ordered by **runtime impact** (what blocks the game from
progressing past the title screen first).

---

## P0 — Blocks Gameplay Right Now

### 1. `clone` / `dup` dropped by transpiler (PARTIALLY FIXED)
- **File:** `engine/transpiler/_expressions.py` ~line 880
- **Was:** `clone`/`dup`/`freeze` all returned receiver (no-op)
- **Fixed:** `clone`/`dup` now emit real method calls; `freeze` still no-op
- **Still needed:** `Array#dup`/`Array#clone` methods not yet added to
  `engine/ruby/array.py` (only `Hash` and `RubyObject` have them)
- **Impact:** Mouse input module's `update_input_table` does
  `@@input_table.clone` — without a real copy, `old_input_table` and
  `cls_input_table` are the same object, so `.clear()` wipes both. Keyboard
  input never reaches `cls_input_table`, so arrow keys don't move the cursor.

### 2. `Sound` module — only 3 of ~35 methods implemented
- **File:** `engine/rgss/mocks.py` line 25
- **Has:** `play_escape`, `play_ok`, `play_cancel`
- **Missing:** `play_cursor`, `play_buzzer`, `play_save`, `play_load`,
  `play_shop`, `play_equip`, `play_actor_damage`, `play_actor_collapse`,
  `play_enemy_damage`, `play_enemy_collapse`, `play_boss_collapse1`,
  `play_boss_collapse2`, `play_battle_start`, `play_enemy_attack`,
  `play_evasion`, `play_magic_evasion`, `play_miss`, `play_recovery`,
  `play_reflection`, `play_use_item`, `play_use_skill`, plus ~11 custom
  `play_poker_*` sounds
- **Impact:** Every cursor move, OK, cancel, save, load, battle action
  calls a `Sound.play_*` method that doesn't exist → `AttributeError`
- **Fix:** Add all missing methods as no-ops (or wire to `Audio.se_play`
  with the RGSS3 default SE files from `Audio/SE/`)

### 3. `Marshal` module — not in namespace at all
- **File:** nowhere (referenced as bare `Marshal` in transpiled code)
- **Used by:** `scripts/005_DataManager.rb` (save/load),
  `scripts/072_Window_EquipItem.rb` (deep copy via
  `Marshal.load(Marshal.dump(x))`), `scripts/126_みんと_マスター.rb`
- **Impact:** Save/load crashes; equipment screen deep-copy crashes
- **Fix:** Add `Marshal` class to `main.py` namespace with `dump`/`load`
  using Python's `pickle` or `copy.deepcopy` for the deep-copy pattern

### 4. `Tilemap` class — not implemented at all
- **File:** nowhere
- **Used by:** `scripts/051_Spriteset_Map.rb` line 37
  (`@tilemap = Tilemap.new(@viewport1)`)
- **Impact:** Map scene crashes immediately — no tilemap rendering
- **Fix:** Implement `Tilemap` class in `engine/core/` with bitmap tileset
  loading and 9-slice layer rendering per RGSS3 spec (see
  `.tmp/rgss/gc_tilemap.html`)

---

## P1 — Needed for Scene Transitions / Audio

### 5. `Graphics.freeze` — no-op stub
- **File:** `engine/core/graphics.py` line 158
- **Was:** `pass` (no-op)
- **Should:** Snapshot the current screen to a bitmap for use in
  `Graphics.transition` (fade from frozen frame to new frame)
- **Impact:** Scene transitions don't show the previous scene fading out
- **Fix:** Use `SDL_RenderReadPixels` (already used in `snap_to_bitmap`)
  to capture the screen, store it, and have `transition` blend from it

### 6. `Graphics.transition` — just calls `wait(n)`
- **File:** `engine/core/graphics.py` line 163
- **Was:** `Graphics.wait(duration)` — no visual transition
- **Should:** Fade/blend from the frozen bitmap to the new frame over
  *duration* frames
- **Impact:** Scene changes are instant cuts, no fade transition

### 7. `Audio` module — all playback is no-op
- **File:** `engine/rgss/mocks.py` line 41
- **Has:** `bgm_play`, `bgs_play`, `me_play`, `se_play` (all `pass`)
- **Missing:** `bgm_stop`, `bgm_fade`, `bgs_stop`, `bgs_fade`, `me_stop`,
  `me_fade`, `se_stop`, `bgm_pos`, `bgs_pos`, plus `Audio.setup_midi`
- **Impact:** No music or sound effects play
- **Fix:** Wire to SDL2_mixer (or SDL_mixer) for real audio playback.
  Load from `unpacked_game/Audio/BGM/`, `BGS/`, `ME/`, `SE/`

### 8. `RPG::BGM`/`BGS`/`SE`/`ME` — all no-op
- **File:** `engine/rgss/mocks.py` line 296+
- **Has:** `play`/`stop`/`fade`/`setup`/`last` (all `pass`/`None`)
- **Impact:** `Scene_Title` calls `RPG::BGS.stop` / `RPG::ME.stop` —
  works (no-op) but no audio state tracking
- **Fix:** Track current BGM/BGS/SE/ME state, delegate to `Audio` module

---

## P2 — Needed for Full Feature Parity

### 9. `Plane.render` — stub (`pass`)
- **File:** `engine/core/renderables.py` line 473
- **Was:** `# TODO: Tiled rendering` / `pass`
- **Should:** Tile the bitmap across the viewport with ox/oy offset
- **Impact:** Parallax backgrounds, fog effects don't render
- **Fix:** Implement tiled blit loop in `render()`

### 10. `Window.update` — no-op (`pass`)
- **File:** `engine/core/renderables.py` line 724
- **Was:** `pass`
- **Should:** Update open/close animation (adjust `openness` toward
  target based on `_opening`/`_closing` flags)
- **Note:** `Window_Base` (script) overrides `update` to call
  `update_open`/`update_close`, so this may be fine as no-op for the
  base class. Verify.

### 11. `File.open` / `File#read` / `File#write` — stubs
- **File:** `engine/rgss/mocks.py` line 242
- **Was:** `read` returns `""`, `write` returns `0`, both no-op
- **Should:** Real file I/O for save/load (used with `Marshal.dump`/`load`)
- **Impact:** Save/load doesn't work
- **Fix:** Implement real file open/read/write/close using Python `open()`

### 12. `define_method` — no-op stub
- **File:** `engine/ruby/metaprogramming.py` line 67
- **Was:** `pass`
- **Should:** Define a method on the class from a block
- **Impact:** Scripts using `define_method` for dynamic method creation
  silently get no method → `AttributeError` when called
- **Note:** No scripts currently use `define_method` (grep found 0), so
  low priority

### 13. `instance_eval` / `class_eval` / `module_eval` (no-block form) — no-op
- **File:** `engine/ruby/metaprogramming.py` lines 50-65
- **Was:** `pass` for the string-form eval
- **Note:** The **block form** IS handled (inlined by transpiler,
  `_statements.py` line 776). Only the string form (`instance_eval %Q{...}`)
  is a no-op.
- **Used by:** `scripts/216_cacao_Poker_v2___.rb` (string eval for
  dynamic method definition), `scripts/317_BMSP強制セーブ.rb` (alias
  via string eval)
- **Impact:** Poker minigame and forced-save features may not work
- **Fix:** Would require transpiling Ruby strings at runtime — complex.
  Low priority unless those features are needed.

### 14. `Enumerable` / `Comparable` / `Kernel` / `Singleton` — empty placeholders
- **File:** `engine/ruby/metaprogramming.py` lines 36-72
- **Was:** Empty classes (no methods)
- **Should:** `Enumerable` provides `select`/`reject`/`map`/`find`/`inject`/
  `min`/`max`/`sort`/`count`/`include?` etc. via `each`. `Comparable`
  provides `<`/`>`/`<=`/`>=`/`between?` via `<=>`.
- **Impact:** Classes that `include Enumerable` but don't define their own
  `select`/`map`/etc. will get `AttributeError`
- **Note:** `Array`/`Hash` define most of these directly, so the empty
  placeholders work for now. Only matters for custom classes that rely
  on `Enumerable` mixin methods.

### 15. `freeze` — returns receiver (no-op)
- **File:** `engine/transpiler/_expressions.py` line 883
- **Was:** `freeze` returns receiver (object not actually frozen)
- **Should:** Make object immutable; `frozen?` returns true
- **Impact:** Scripts that check `frozen?` get wrong answer. No scripts
  currently check `frozen?` on non-Graphics objects.
- **Note:** `Graphics.freeze` is a different thing (screen snapshot, #5)

### 16. `attr` — no-op
- **File:** `engine/ruby/macros.py` line 100
- **Was:** `pass`
- **Should:** `attr(:name)` == `attr_reader(:name)`;
  `attr(:name, true)` == `attr_accessor(:name)`
- **Impact:** Classes using `attr` instead of `attr_reader`/`attr_accessor`
  don't get accessors
- **Note:** Check if any scripts use `attr` — if not, low priority

---

## Transpiler No-Op Routes (for reference)

These are in `engine/transpiler/_expressions.py`:

| Line | Pattern | Current Behavior |
|------|---------|-----------------|
| 868-876 | `instance_eval`/`class_eval`/`module_eval`/`define_method` | Dropped to bare function call (no-op stubs) |
| 883 | `freeze` | Returns receiver (no-op) |
| 884-889 | `dup`/`clone` | **FIXED** — now calls real method |

## Engine Stub Methods (for reference)

| File | Method | Current Behavior |
|------|--------|-----------------|
| `graphics.py:158` | `Graphics.freeze` | `pass` |
| `graphics.py:163` | `Graphics.transition` | `wait(n)` only |
| `graphics.py:213` | `Graphics.play_movie` | `pass` |
| `renderables.py:473` | `Plane.render` | `pass` |
| `renderables.py:724` | `Window.update` | `pass` |
| `mocks.py:25-39` | `Sound.*` | 3 of ~35 methods |
| `mocks.py:41-56` | `Audio.*` | all `pass` |
| `mocks.py:242-251` | `File#read`/`write`/`close` | stubs |
| `mocks.py:296+` | `RPG::BGM`/`BGS`/`SE`/`ME` | all `pass`/`None` |
| `metaprogramming.py:50-67` | `instance_eval`/`class_eval`/`module_eval`/`define_method` (string form) | `pass` |
| `metaprogramming.py:36-72` | `Enumerable`/`Comparable`/`Kernel`/`Singleton` | empty classes |
| `macros.py:100` | `attr` | `pass` |
