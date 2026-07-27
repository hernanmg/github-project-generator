from gpg.infrastructure.github.models import GitHubProject


class GitHubProjectMapper:
    """Maps GraphQL responses to GitHubProject."""

    @staticmethod
    def from_graphql(
        data: dict,
    ) -> GitHubProject:

        return GitHubProject(
            id=data["id"],
            number=data["number"],
            title=data["title"],
            # description=data.get("shortDescription"),
            # closed=data["closed"],
        )