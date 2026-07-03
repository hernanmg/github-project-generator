from dataclasses import dataclass, field

from gpg.domain.entity import Entity


@dataclass(slots=True)
class Epic(Entity):
    """Represents a project epic."""

    name: str
    description: str = ""

    features: list = field(default_factory=list)

    def add_feature(self, feature) -> None:
        self.features.append(feature)