from typing import Any

from gpg.infrastructure.github import (
    GitHubContext,
    GraphQLClient,
)
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories.base_repository import BaseRepository
from gpg.infrastructure.github.models import GitHubField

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

        fields = []

        for node in data["node"]["fields"]["nodes"]:

            fields.append(
                GitHubField(
                    id=node["id"],
                    name=node["name"],
                    data_type=node["dataType"],
                )
            )

        return fields
    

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

        return GitHubField(
            id=field["id"],
            name=field["name"],
            data_type=field["dataType"],
        )