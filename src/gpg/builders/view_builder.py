from gpg.domain import Project, View
from gpg.infrastructure.github.models import GitHubProject
from gpg.infrastructure.github.models.github_view import GitHubView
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
    ) -> list[GitHubView]:

        views = []

        for view in project.views:
            views.append(
                self._create_view(
                    github_project,
                    view,
                )
            )

        return views    
            

    def _create_view(
        self,
        github_project: GitHubProject,
        view: View,
    ) -> GitHubView:

        return self._view_repository.create_view(
            project_id=github_project.id,
            name=view.name,
            layout=view.layout,
        )