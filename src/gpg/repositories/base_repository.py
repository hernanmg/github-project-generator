from typing import Any

from gpg.infrastructure.github import (
    GitHubContext,
    GraphQLClient,
)
from gpg.infrastructure.github.query_loader import QueryLoader


class BaseRepository:

    def __init__(
        self,
        graphql: GraphQLClient,
        loader: QueryLoader,
        context: GitHubContext,
    ) -> None:

        self._graphql = graphql
        self._loader = loader
        self._context = context

    def query(
        self,
        name: str,
        variables: dict[str, Any] | None = None,
    ) -> dict[str, Any]:

        query = self._loader.load_query(name)

        return self._graphql.execute(
            query,
            variables,
        )

    def mutation(
        self,
        name: str,
        variables: dict[str, Any] | None = None,
    ) -> dict[str, Any]:

        mutation = self._loader.load_mutation(name)

        return self._graphql.execute(
            mutation,
            variables,
        )