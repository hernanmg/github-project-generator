from dataclasses import dataclass

from gpg.domain.entity import Entity


@dataclass(slots=True)
class CustomField(Entity):
    """Represents a GitHub Project custom field."""

    name: str
    field_type: str