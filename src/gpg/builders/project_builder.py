from matplotlib.style import context

from gpg.domain import Project
from gpg.repositories import ProjectRepository
from gpg.generation import GenerationContext

class ProjectBuilder:
    """Builds GitHub projects from domain projects."""

    def __init__(
        self,
        project_repository: ProjectRepository,
    ) -> None:

        self._project_repository = project_repository

    def build(
        self,
        context: GenerationContext,
    ) -> None:

        context.github_project = (
            self._project_repository.create_project(
                context.project.name,
            )
        )