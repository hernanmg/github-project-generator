from dataclasses import dataclass


@dataclass(slots=True)
class Entity:
    """Base class for all domain entities."""

    id: str