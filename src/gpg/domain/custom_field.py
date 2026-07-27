from dataclasses import dataclass, field

from gpg.domain.entity import Entity
from gpg.domain.field_option import FieldOption


@dataclass(slots=True)
class CustomField(Entity):
    """Represents a GitHub Project custom field."""

    id: str

    name: str

    field_type: str

    options: list[FieldOption] = field(
        default_factory=list,
    )