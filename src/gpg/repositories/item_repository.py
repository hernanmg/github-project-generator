from gpg.infrastructure.github import (
    GitHubContext,
    GraphQLClient,
)
from gpg.infrastructure.github.mappers import GitHubItemMapper
from gpg.infrastructure.github.models import GitHubItem
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories.base_repository import BaseRepository


class ItemRepository(BaseRepository):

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

    def list_items(
        self,
        project_id: str,
    ) -> list[GitHubItem]:

        data = self.query(
            "list_items.graphql",
            {
                "projectId": project_id,
            },
        )

        return [
            GitHubItemMapper.from_graphql(item)
            for item in data["node"]["items"]["nodes"]
        ]

    def create_draft_issue(
        self,
        project_id: str,
        title: str,
        body: str = "",
    ) -> GitHubItem:

        data = self.mutation(
            "create_draft_issue.graphql",
            {
                "projectId": project_id,
                "title": title,
                "body": body,
            },
        )
        graphql_item = data["addProjectV2DraftIssue"]["projectItem"]

        return GitHubItemMapper.from_graphql(
            graphql_item
        )