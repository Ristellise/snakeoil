"""RGSS engine-specific classes and functions.

Mock/stub implementations of RGSS builtins (RPG, Sound, Audio, Win32API) and
RGSS entry points (rgss_main, load_data, msgbox). These are crash-free shims."""

from .mocks import Win32API, Sound, Audio, RPG, Thread, File, FileTest, Dir
from .functions import load_data, save_data, msgbox, msgbox_p, rgss_main, rgss_stop

__all__ = [
    "Win32API",
    "Sound",
    "Audio",
    "Thread",
    "File",
    "FileTest",
    "Dir",
    "RPG",
    "load_data",
    "save_data",
    "msgbox",
    "msgbox_p",
    "rgss_main",
    "rgss_stop",
]
