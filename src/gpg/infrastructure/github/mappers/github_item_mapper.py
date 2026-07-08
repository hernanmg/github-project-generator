from gpg.infrastructure.github.models import GitHubItem


class GitHubItemMapper:
    """Maps GraphQL responses to GitHubItem."""

    @staticmethod
    def from_graphql(
        data: dict,
    ) -> GitHubItem:

        return GitHubItem(
            id=data["id"],
        )