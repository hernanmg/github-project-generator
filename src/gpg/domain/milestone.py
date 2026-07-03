from dataclasses import dataclass

from gpg.domain.entity import Entity


@dataclass(slots=True)
class Milestone(Entity):
    """Represents a project milestone."""

    title: str
    description: str = ""