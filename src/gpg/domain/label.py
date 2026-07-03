from dataclasses import dataclass

from gpg.domain.entity import Entity
from gpg.domain.value_objects import Color


@dataclass(slots=True)
class Label(Entity):
    """Represents a project label."""

    name: str
    color: Color