from dataclasses import dataclass

from gpg.domain.entity import Entity


@dataclass(slots=True)
class View(Entity):
    """Represents a GitHub Project view."""

    name: str
    layout: str