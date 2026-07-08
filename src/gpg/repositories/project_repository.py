from typing import Any

from gpg.infrastructure.github import GraphQLClient
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories.base_repository import BaseRepository


class ProjectRepository(BaseRepository):

    def __init__(
        self,
        graphql: GraphQLClient,
        loader: QueryLoader,
    ) -> None:

        super().__init__(
            graphql,
            loader,
        )

    def viewer(self) -> dict[str, Any]:

        data = self.query("viewer.graphql")

        return data["viewer"]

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

        viewer = self.viewer()

        data = self.mutation(
            "create_project.graphql",
            {
                "ownerId": viewer["id"],
                "title": title,
            },
        )

        return data["createProjectV2"]["projectV2"]