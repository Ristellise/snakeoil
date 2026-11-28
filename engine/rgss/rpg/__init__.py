"""RPG::* data class hierarchy (Phase 1 + Phase 2).

Provides real Python classes for the RGSS3 Marshal data structures so:

1. ``load_data`` reconstructs ``rubymarshal``'s generic ``RubyObject``
   containers into instances of the matching class (via
   :data:`RUBY_CLASS_REGISTRY`), giving them real inheritance
   (``isinstance(w, RPG.EquipItem)``) and ``self.class_() == RPG.Weapon``.
2. Scripts that reopen ``class RPG::UsableItem < RPG::BaseItem`` (etc.) resolve
   the pre-existing class via :data:`FLAT_NAMES` injected into the shared
   namespace, and ``_reopen_class`` merges their methods onto these classes.
3. Native methods defined by the RGSS3 runtime (``UsableItem#for_opponent?``,
   ``Weapon#performance``, ``CommonEvent#autorun?``, ``Animation#to_screen?``,
   etc. — never defined in ``scripts/*.rb``) are present.
"""

from __future__ import annotations

from typing import Any

from .actor import RPG__Actor
from .animation import RPG__Animation
from .armor import RPG__Armor
from .base_item import RPG__BaseItem
from .enemy import RPG__Enemy
from .equip_item import RPG__EquipItem
from .event import (
    RPG__Event,
    RPG__EventCommand,
    RPG__MoveCommand,
    RPG__MoveRoute,
)
from .item import RPG__Item
from .klass import RPG__Class
from .map_data import RPG__Map, RPG__MapInfo
from .skill import RPG__Skill
from .state import RPG__State
from .system import RPG__System
from .tileset import RPG__CommonEvent, RPG__Tileset
from .troop import RPG__Troop
from .usable_item import RPG__UsableItem
from .weapon import RPG__Weapon

# Short name on the ``RPG`` namespace -> engine class.
_TOP_LEVEL: list[tuple[str, type]] = [
    ("BaseItem", RPG__BaseItem),
    ("UsableItem", RPG__UsableItem),
    ("EquipItem", RPG__EquipItem),
    ("Skill", RPG__Skill),
    ("Item", RPG__Item),
    ("Weapon", RPG__Weapon),
    ("Armor", RPG__Armor),
    ("State", RPG__State),
    ("Actor", RPG__Actor),
    ("Class", RPG__Class),
    ("Enemy", RPG__Enemy),
    ("Troop", RPG__Troop),
    ("Animation", RPG__Animation),
    ("Tileset", RPG__Tileset),
    ("CommonEvent", RPG__CommonEvent),
    ("System", RPG__System),
    ("Map", RPG__Map),
    ("MapInfo", RPG__MapInfo),
    ("Event", RPG__Event),
    ("EventCommand", RPG__EventCommand),
    ("MoveRoute", RPG__MoveRoute),
    ("MoveCommand", RPG__MoveCommand),
]

# ``ruby_class_name`` in ``.rvdata2`` Marshal files -> engine class.
RUBY_CLASS_REGISTRY: dict[str, type] = {
    **{f"RPG::{short}": cls for short, cls in _TOP_LEVEL},
    "RPG::BaseItem::Feature": RPG__BaseItem.Feature,
    "RPG::UsableItem::Damage": RPG__UsableItem.Damage,
    "RPG::UsableItem::Effect": RPG__UsableItem.Effect,
    "RPG::Class::Learning": RPG__Class.Learning,
    "RPG::Enemy::Action": RPG__Enemy.Action,
    "RPG::Enemy::DropItem": RPG__Enemy.DropItem,
    "RPG::Troop::Member": RPG__Troop.Member,
    "RPG::Troop::Page": RPG__Troop.Page,
    "RPG::Troop::Page::Condition": RPG__Troop.Page.Condition,
    "RPG::Animation::Frame": RPG__Animation.Frame,
    "RPG::Animation::Timing": RPG__Animation.Timing,
    "RPG::System::Terms": RPG__System.Terms,
    "RPG::System::TestBattler": RPG__System.TestBattler,
    "RPG::System::Vehicle": RPG__System.Vehicle,
    "RPG::Map::Encounter": RPG__Map.Encounter,
    "RPG::Event::Page": RPG__Event.Page,
    "RPG::Event::Page::Condition": RPG__Event.Page.Condition,
    "RPG::Event::Page::Graphic": RPG__Event.Page.Graphic,
}

# Transpiler flat names (``RPG::Foo::Bar`` -> ``RPG__Foo__Bar``) for injection
# into ``main.py``'s ``shared_namespace`` before scripts execute.
FLAT_NAMES: dict[str, type] = {
    name.replace("::", "__"): cls for name, cls in RUBY_CLASS_REGISTRY.items()
}


def register(rpg_cls: Any) -> None:
    """Attach all ``RPG::*`` data classes as attributes on *rpg_cls*."""
    for short, cls in _TOP_LEVEL:
        setattr(rpg_cls, short, cls)
    # Also register RPG::AudioFile, BGM, BGS, ME, SE in RUBY_CLASS_REGISTRY
    for audio_short in ("AudioFile", "BGM", "BGS", "ME", "SE"):
        acls = getattr(rpg_cls, audio_short, None)
        if acls is not None:
            RUBY_CLASS_REGISTRY[f"RPG::{audio_short}"] = acls
            FLAT_NAMES[f"RPG__{audio_short}"] = acls


__all__ = [
    "FLAT_NAMES",
    "RUBY_CLASS_REGISTRY",
    "RPG__Actor",
    "RPG__Animation",
    "RPG__Armor",
    "RPG__BaseItem",
    "RPG__Class",
    "RPG__CommonEvent",
    "RPG__Enemy",
    "RPG__EquipItem",
    "RPG__Event",
    "RPG__EventCommand",
    "RPG__Item",
    "RPG__Map",
    "RPG__MapInfo",
    "RPG__MoveCommand",
    "RPG__MoveRoute",
    "RPG__Skill",
    "RPG__State",
    "RPG__System",
    "RPG__Tileset",
    "RPG__Troop",
    "RPG__UsableItem",
    "RPG__Weapon",
    "register",
]
