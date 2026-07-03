from __future__ import annotations

from dataclasses import dataclass, field

from gpg.domain.entity import Entity
from gpg.domain.epic import Epic


@dataclass(slots=True)
class Phase(Entity):
    """Represents a project phase."""

    name: str
    description: str = ""

    epics: list[Epic] = field(default_factory=list)

    def add_epic(self, epic: Epic) -> None:
        self.epics.append(epic)