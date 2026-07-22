from gpg.domain import Project, View
from gpg.generation.generation_context import GenerationContext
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
        context: GenerationContext,
    ) -> None:

        for view in context.project.views:

            github_view = self._view_repository.create_view(
                project_id=context.github_project.id if context.github_project is not None else "",
                name=view.name,
                layout=view.layout,
            )

            context.github_views.append(
                github_view,
            )    
            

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