"""Runtime orchestration helpers: CLI, game project preparation, namespace, and script runner."""

from .cli import build_parser, main
from .namespace import build_script_namespace
from .project import discover_games, extract_scripts_from_bytes, prepare_game_scripts, resolve_game_dir
from .runner import load_scripts

__all__ = [
    "build_parser",
    "build_script_namespace",
    "discover_games",
    "extract_scripts_from_bytes",
    "load_scripts",
    "main",
    "prepare_game_scripts",
    "resolve_game_dir",
]
