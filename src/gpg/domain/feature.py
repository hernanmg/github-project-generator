from __future__ import annotations

from dataclasses import dataclass, field

from gpg.domain.entity import Entity
from gpg.domain.task import Task


@dataclass(slots=True)
class Feature(Entity):
    """Represents a project feature."""

    name: str
    description: str = ""

    tasks: list[Task] = field(default_factory=list)

    def add_task(self, task: Task) -> None:
        self.tasks.append(task)