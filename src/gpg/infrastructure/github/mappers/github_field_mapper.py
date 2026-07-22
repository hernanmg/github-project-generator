from gpg.infrastructure.github.mappers.github_field_option_mapper import GitHubFieldOptionMapper
from gpg.infrastructure.github.models import GitHubField
from gpg.infrastructure.github.models.github_field_option import GitHubFieldOption


class GitHubFieldMapper:
    """Maps GraphQL responses to GitHubField."""

    @staticmethod
    def from_graphql(
        data: dict,
    ) -> GitHubField:

        options = [
            GitHubFieldOptionMapper.from_graphql(option)
            for option in data.get("options", [])
        ]

        return GitHubField(
            id=data["id"],
            name=data["name"],
            data_type=data["dataType"],
            options=options,
        )