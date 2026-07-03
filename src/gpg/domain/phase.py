from dataclasses import dataclass, field

from gpg.domain.entity import Entity


@dataclass(slots=True)
class Phase(Entity):
    """Represents a project phase."""

    name: str
    description: str = ""

    epics: list = field(default_factory=list)

    def add_epic(self, epic) -> None:
        self.epics.append(epic)