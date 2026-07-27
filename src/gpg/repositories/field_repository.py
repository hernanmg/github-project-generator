
from gpg.domain.field_option import FieldOption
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

        graphql_field = data["createProjectV2Field"]["projectV2Field"]

        return GitHubFieldMapper.from_graphql(
            graphql_field,
        )
    
    def create_single_select_field(
        self,
        project_id: str,
        name: str,
        options: list[FieldOption],
    ) -> GitHubField:
        
        variables = {
            "projectId": project_id,
            "name": name,
            "options": [
                {
                    "name": option.name,
                    "color": option.color.value,
                    "description": option.description,
                }
                for option in options
            ],
        }
        
        data = self.mutation(
            "create_single_select_field.graphql",
            variables,
        )
        print(data)
        graphql_field = data["createProjectV2Field"]["projectV2Field"]

        return GitHubFieldMapper.from_graphql(
            graphql_field,
        )
    

    def create_number_field(
        self,
        project_id: str,
        name: str,
    ) -> GitHubField:

        data = self.mutation(
            "create_number_field.graphql",
            {
                "projectId": project_id,
                "name": name,
            },
        )

        return GitHubFieldMapper.from_graphql(
            data["createProjectV2Field"]["projectV2Field"],
        )
    
    def create_date_field(
        self,
        project_id: str,
        name: str,
    ) -> GitHubField:

        data = self.mutation(
            "create_date_field.graphql",
            {
                "projectId": project_id,
                "name": name,
            },
        )

        return GitHubFieldMapper.from_graphql(
            data["createProjectV2Field"]["projectV2Field"],
        )