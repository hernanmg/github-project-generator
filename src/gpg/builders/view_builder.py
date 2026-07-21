from gpg.domain import Project, View
from gpg.infrastructure.github.models import GitHubProject
from gpg.repositories import ViewRepository


class ViewBuilder:
    """Builds GitHub project views."""

    def __init__(
        self,
        view_repository: ViewRepository,
    ) -> None:

        self._view_repository = view_repository

    def build(
        self,
        github_project: GitHubProject,
        project: Project,
    ) -> None:

        for view in project.views:
            self._create_view(
                github_project,
                view,
            )

    def _create_view(
        self,
        github_project: GitHubProject,
        view: View,
    ) -> None:

        self._view_repository.create_view(
            project_id=github_project.id,
            name=view.name,
            layout=view.layout,
        )