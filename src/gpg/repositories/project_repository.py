from typing import Any

from gpg.infrastructure.github import GraphQLClient
from gpg.infrastructure.github.query_loader import QueryLoader


class ProjectRepository:

    def __init__(
        self,
        graphql: GraphQLClient,
        loader: QueryLoader,
    ) -> None:

        self._graphql = graphql
        self._loader = loader

    def viewer(self) -> dict[str, Any]:

        query = self._loader.load_query(
            "viewer.graphql"
        )

        return self._graphql.execute(query)["viewer"]

    def list_projects(
        self,
    ) -> list[dict[str, Any]]:

        query = self._loader.load_query(
            "list_projects.graphql"
        )

        data = self._graphql.execute(query)

        return data["viewer"]["projectsV2"]["nodes"]