from typing import Any

from gpg.infrastructure.github import (
    GitHubContext,
    GraphQLClient,
)
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories.base_repository import BaseRepository
from gpg.infrastructure.github.models import GitHubField
from gpg.infrastructure.github.mappers import GitHubFieldMapper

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
    ) -> list[GitHubField]:

        data = self.query(
            "list_fields.graphql",
            {
                "projectId": project_id,
            },
        )

        return [
        GitHubFieldMapper.from_graphql(field)
        for field in data["node"]["fields"]["nodes"]
    ]
    

    def create_text_field(
        self,
        project_id: str,
        name: str,
    ) -> GitHubField:

        data = self.mutation(
            "create_text_field.graphql",
            {
                "projectId": project_id,
                "name": name,
            },
        )

        field = data["createProjectV2Field"]["projectV2Field"]

        return GitHubFieldMapper.from_graphql(
        data["createProjectV2Field"]["projectV2Field"]
    )