"""`upscale` mod — Self-contained Sharp Bilinear + HiDPI UI monkeypatch package."""

from .compositor import (
    ensure_window_upscaled,
    install,
    render_frame_to_target,
    toggle_fullscreen,
    uninstall,
)
from .sharp_bilinear import blit_sharp_bilinear

__all__ = [
    "blit_sharp_bilinear",
    "ensure_window_upscaled",
    "install",
    "render_frame_to_target",
    "toggle_fullscreen",
    "uninstall",
]
