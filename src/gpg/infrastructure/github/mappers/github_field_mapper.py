from gpg.infrastructure.github.models import GitHubField


class GitHubFieldMapper:
    """Maps GraphQL responses to GitHubField."""

    @staticmethod
    def from_graphql(
        data: dict,
    ) -> GitHubField:

        return GitHubField(
            id=data["id"],
            name=data["name"],
            data_type=data["dataType"],
        )