from dataclasses import dataclass, field

from gpg.domain.entity import Entity


@dataclass(slots=True)
class Task(Entity):
    """Represents the smallest unit of work."""

    name: str
    status: str = "Todo"
    description: str = ""
    field_values: dict[str, str] = field(
        default_factory=dict,
    )