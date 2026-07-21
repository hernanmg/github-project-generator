from gpg.builders import (
    FieldBuilder,
    ItemBuilder,
    ProjectBuilder,
    ViewBuilder,
)
from gpg.domain import Project
from gpg.infrastructure.github.models import GitHubProject


class ProjectGenerator:
    """Generates a GitHub Project from a domain project."""

    def __init__(
        self,
        project_builder: ProjectBuilder,
        field_builder: FieldBuilder,
        view_builder: ViewBuilder,
        item_builder: ItemBuilder,
    ) -> None:

        self._project_builder = project_builder

        self._field_builder = field_builder

        self._view_builder = view_builder

        self._item_builder = item_builder

    def generate(
        self,
        project: Project,
    ) -> GitHubProject:

        github_project = self._project_builder.build(
            project,
        )

        self._field_builder.build(
            github_project,
            project,
        )

        self._view_builder.build(
            github_project,
            project,
        )

        self._item_builder.build(
            github_project,
            project,
        )

        return github_project