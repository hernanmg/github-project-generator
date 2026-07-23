from dataclasses import dataclass

from gpg.domain.entity import Entity


@dataclass(slots=True)
class Task(Entity):
    """Represents the smallest unit of work."""

    name: str
    status: str = "Todo"
    description: str = ""
