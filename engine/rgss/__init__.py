"""RGSS engine-specific classes and functions.

Mock/stub implementations of RGSS builtins (RPG, Sound, Audio, Win32API) and
RGSS entry points (rgss_main, load_data, msgbox). These are crash-free shims."""

from engine.win32 import Win32API

from .functions import load_data, msgbox, msgbox_p, rgss_main, rgss_stop, save_data
from .mocks import RPG, Audio, Dir, File, FileTest, Sound, Thread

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
