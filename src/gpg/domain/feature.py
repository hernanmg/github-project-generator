from dataclasses import dataclass, field

from gpg.domain.entity import Entity


@dataclass(slots=True)
class Feature(Entity):
    """Represents a project feature."""

    name: str
    description: str = ""

    tasks: list = field(default_factory=list)

    def add_task(self, task) -> None:
        self.tasks.append(task)