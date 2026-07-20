from gpg.domain import Project
from gpg.infrastructure.github.models import GitHubProject
from gpg.repositories import ProjectRepository


class ProjectBuilder:
    """Builds GitHub projects from domain projects."""

    def __init__(
        self,
        repository: ProjectRepository,
    ) -> None:

        self._repository = repository

    def build(
        self,
        project: Project,
    ) -> GitHubProject:

        return self._repository.create_project(
            project.name,
        )