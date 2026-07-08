from gpg.infrastructure.github.models import GitHubItem


class GitHubItemMapper:

    @staticmethod
    def from_graphql(
        data: dict,
    ) -> GitHubItem:

        content = data.get("content") or {}

        return GitHubItem(
            id=data["id"],
            type=data["type"],
            title=content.get("title"),
            body=content.get("body"),
        )