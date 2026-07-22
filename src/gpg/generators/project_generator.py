from gpg.builders import (
    FieldBuilder,
    ItemBuilder,
    ProjectBuilder,
    ViewBuilder,
)
from gpg.domain import Project
from gpg.generation.generation_context import GenerationContext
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
    ) -> GenerationContext:

        context = GenerationContext(
            project=project,
        )

        self._project_builder.build(context)

        self._field_builder.build(context)

        self._view_builder.build(context)

        self._item_builder.build(context)

        return context