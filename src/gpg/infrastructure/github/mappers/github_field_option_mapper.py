from gpg.infrastructure.github.models.github_field_option import GitHubFieldOption


class GitHubFieldOptionMapper:

    @staticmethod
    def from_graphql(
        data: dict,
    ) -> GitHubFieldOption:

        return GitHubFieldOption(
            id=data["id"],
            name=data["name"],
        )