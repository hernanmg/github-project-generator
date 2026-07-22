from gpg.infrastructure.github import (
    GitHubContext,
    GraphQLClient,
)
from gpg.infrastructure.github.mappers import (
    GitHubViewMapper,
)
from gpg.infrastructure.github.models import (
    GitHubView,
)
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories.base_repository import BaseRepository


class ViewRepository(BaseRepository):

    def __init__(
        self,
        graphql: GraphQLClient,
        loader: QueryLoader,
        context: GitHubContext,
    ) -> None:

        super().__init__(
            graphql,
            loader,
            context,
        )

    def list_views(
        self,
        project_id: str,
    ) -> list[GitHubView]:

        data = self.query(
            "list_views.graphql",
            {
                "projectId": project_id,
            },
        )

        return [
            GitHubViewMapper.from_graphql(view)
            for view in data["node"]["views"]["nodes"]
        ]

    def create_view(
        self,
        project_id: str,
        name: str,
        layout: str,
    ) -> GitHubView:

        data = self.mutation(
            "create_view.graphql",
            {
                "projectId": project_id,
                "name": name,
                "layout": layout,
            },
        )
        graphql_view = data["createProjectV2View"]["view"]
        
        return GitHubViewMapper.from_graphql(
            graphql_view
        )