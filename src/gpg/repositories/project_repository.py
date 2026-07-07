from gpg.infrastructure.github import GraphQLClient


class ProjectRepository:
    """Repository for GitHub Projects."""

    def __init__(
        self,
        graphql: GraphQLClient,
    ) -> None:
        self._graphql = graphql

    def viewer(self) -> dict:

        query = """
        query {
            viewer {
                id
                login
            }
        }
        """

        return self._graphql.execute(query)["viewer"]