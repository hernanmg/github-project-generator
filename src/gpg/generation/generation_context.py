from dataclasses import dataclass, field

from gpg.domain import Project
from gpg.infrastructure.github.models import (
    GitHubField,
    GitHubItem,
    GitHubProject,
    GitHubView,
)


@dataclass(slots=True)
class GenerationContext:

    project: Project

    github_project: GitHubProject | None = None

    github_fields: list[GitHubField] = field(
        default_factory=list,
    )

    github_views: list[GitHubView] = field(
        default_factory=list,
    )

    github_items: list[GitHubItem] = field(
        default_factory=list,
    )