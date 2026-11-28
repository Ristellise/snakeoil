"""RPG::Actor — the data class for actors.

Definition mirrored from the RGSS3 helpfile (``gc_rpg_actor.html``).
Superclass: ``RPG::BaseItem``.

Pre-defined here so ``load_data`` reconstructs Marshal objects into real
``RPG__Actor`` instances (via ``RUBY_CLASS_REGISTRY``) and so methods added to
``RPG::BaseItem`` by scripts (e.g. ``f_limit_param``) are inherited. Without
this, loaded actors are generic proxies and ``RPG.Actor`` is missing, so
``feature_objects``-driven code returns ``nil`` and crashes.
"""

from engine.ruby.array import Array
from engine.ruby.macros import attr_accessor

from .base_item import RPG__BaseItem


class RPG__Actor(RPG__BaseItem):
    attr_accessor(
        'nickname', 'class_id', 'initial_level', 'max_level',
        'character_name', 'character_index', 'face_name', 'face_index',
        'equips',
    )

    def __init__(self) -> None:
        super().__init__()
        self._nickname = ''
        self._class_id = 1
        self._initial_level = 1
        self._max_level = 99
        self._character_name = ''
        self._character_index = 0
        self._face_name = ''
        self._face_index = 0
        self._equips = Array([0, 0, 0, 0, 0])
