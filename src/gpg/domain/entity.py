from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Entity:
    """Base class for all domain entities."""

    id: str