"""Optional engine enhancements (`--mods`).

When `--mods` is not passed on the CLI, `enabled(...)` is always `False` and
the engine runs 100% vanilla RGSS3 with zero overhead.
"""

from __future__ import annotations

MOD_SPECS: dict[str, str] = {
    "ao": "Directionally extended (+5px) & Dual-Kawase-softened shadow masks + wall-base AO (default)",
    "shadows": "MV-style elliptical foot shadows under map characters, NPCs, and battle enemies (default)",
    "upscale": "Sharp Bilinear (antialiased Nearest Neighbor) high-DPI window upscaling + F11 fullscreen (default)",
    "turbo": "Fast-forward gameplay while holding Tab or toggling F4 (default)",
    "zoom": "Live map camera zoom with - / = / 0 or mouse wheel (default)",
    "bloom": "Subtle high-threshold Dual Kawase highlight glow (opt-in)",
    "xray": "Toggleable passability & event trigger overlay with F10 (opt-in)",
}

DEFAULT_MODS: tuple[str, ...] = ("ao", "shadows", "upscale", "turbo", "zoom")

_active: set[str] = set()


def configure(spec: str | None) -> list[str]:
    """Activate mods from a CLI spec (`None`, `'all'`, `'default'`, or `'ao,turbo'`)."""
    _active.clear()
    if not spec:
        return []
    tokens = [t.strip().lower() for t in spec.split(",") if t.strip()]
    if not tokens or tokens == ["default"]:
        _active.update(DEFAULT_MODS)
    elif "all" in tokens:
        _active.update(MOD_SPECS.keys())
    else:
        for tok in tokens:
            if tok in MOD_SPECS:
                _active.add(tok)
            else:
                import sys

                print(
                    f"[Mods] Unknown mod '{tok}' (available: {', '.join(MOD_SPECS)})",
                    file=sys.stderr,
                )
    if "upscale" in _active:
        from . import upscale

        upscale.install()
    else:
        from . import upscale

        upscale.uninstall()
    return sorted(_active)


def enabled(name: str) -> bool:
    """Return True if *name* is currently active."""
    return name in _active


def active_mods() -> tuple[str, ...]:
    """Return sorted tuple of active mod names."""
    return tuple(sorted(_active))
