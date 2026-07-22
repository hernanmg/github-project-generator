from dataclasses import dataclass, field

from gpg.infrastructure.github.models import (
    GitHubField,
    GitHubItem,
    GitHubView,
)


@dataclass(slots=True)
class GenerationIndex:

    items: dict[int, GitHubItem] = field(default_factory=dict)

    fields: dict[str, GitHubField] = field(default_factory=dict)

    views: dict[str, GitHubView] = field(default_factory=dict)