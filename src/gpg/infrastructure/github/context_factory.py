from gpg.infrastructure.github import GraphQLClient
from gpg.infrastructure.github.context import GitHubContext
from gpg.infrastructure.github.query_loader import QueryLoader


class GitHubContextFactory:
    """Builds a GitHubContext from the authenticated user."""

    def __init__(
        self,
        graphql: GraphQLClient,
        loader: QueryLoader,
    ) -> None:

        self._graphql = graphql
        self._loader = loader

    def create(
        self,
    ) -> GitHubContext:

        query = self._loader.load_query(
            "viewer.graphql"
        )

        data = self._graphql.execute(query)

        viewer = data["viewer"]

        return GitHubContext(
            viewer_id=viewer["id"],
            viewer_login=viewer["login"],
        )