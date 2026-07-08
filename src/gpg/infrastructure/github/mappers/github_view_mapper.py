from gpg.infrastructure.github.models import GitHubView


class GitHubViewMapper:
    """Maps GraphQL responses to GitHubView."""

    @staticmethod
    def from_graphql(
        data: dict,
    ) -> GitHubView:

        return GitHubView(
            id=data["id"],
            name=data["name"],
            layout=data["layout"],
        )