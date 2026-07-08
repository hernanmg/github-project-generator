from typing import Any

from gpg.infrastructure.github import GraphQLClient
from gpg.infrastructure.github.context import GitHubContext
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories.base_repository import BaseRepository


class ProjectRepository(BaseRepository):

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


    def list_projects(
        self,
    ) -> list[dict[str, Any]]:

        data = self.query(
            "list_projects.graphql"
        )

        return data["viewer"]["projectsV2"]["nodes"]
    
    def create_project(
        self,
        title: str,
    ) -> dict[str, Any]:

        data = self.mutation(
            "create_project.graphql",
            {
                "ownerId": self._context.viewer_id,
                "title": title,
            },
        )

        return data["createProjectV2"]["projectV2"]
    

    def get_project(
        self,
        number: int,
    ) -> dict[str, Any] | None:

        data = self.query(
            "get_project.graphql",
            {
                "owner": self._context.viewer_login,
                "number": number,
            },
        )

        return data["user"]["projectV2"]