from __future__ import annotations

from dataclasses import dataclass, field

from gpg.domain.entity import Entity
from gpg.domain.feature import Feature


@dataclass(slots=True)
class Epic(Entity):
    """Represents a project epic."""

    name: str
    description: str = ""

    features: list[Feature] = field(default_factory=list)

    def add_feature(self, feature: Feature) -> None:
        self.features.append(feature)