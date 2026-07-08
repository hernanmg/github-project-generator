from typing import Any

from gpg.infrastructure.github import (
    GitHubContext,
    GraphQLClient,
)
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories.base_repository import BaseRepository


class FieldRepository(BaseRepository):
    """Repository for GitHub Project fields."""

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

    def list_fields(
        self,
        project_id: str,
    ) -> list[dict[str, Any]]:

        data = self.query(
            "list_fields.graphql",
            {
                "projectId": project_id,
            },
        )

        return data["node"]["fields"]["nodes"]