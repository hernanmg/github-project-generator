from dataclasses import dataclass

from gpg.domain.field_option_color import FieldOptionColor


@dataclass(slots=True, frozen=True)
class FieldOption:

    name: str
    color: FieldOptionColor
    description: str | None = None