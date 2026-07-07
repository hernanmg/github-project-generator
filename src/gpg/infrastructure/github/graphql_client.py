from typing import Any

from gpg.infrastructure.github.client import GitHubClient


class GraphQLClient:
    """GitHub GraphQL client."""

    def __init__(
        self,
        client: GitHubClient,
    ) -> None:
        self._client = client

    def execute(
        self,
        query: str,
        variables: dict[str, Any] | None = None,
    ) -> dict[str, Any]:

        response = self._client.post(
            "/graphql",
            json={
                "query": query,
                "variables": variables or {},
            },
        )

        payload = response.json()

        if "errors" in payload:
            raise RuntimeError(payload["errors"])

        return payload["data"]