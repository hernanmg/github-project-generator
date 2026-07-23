from dataclasses import dataclass, field

from .github_field_option import GitHubFieldOption


@dataclass(slots=True, frozen=True)
class GitHubField:

    id: str

    name: str

    data_type: str

    options: list[GitHubFieldOption] = field(
        default_factory=list,
    )

    def get_option(
        self,
        name: str,
    ) -> GitHubFieldOption:

        for option in self.options:
            if option.name == name:
                return option

        raise ValueError(
            f"Option '{name}' not found in field '{self.name}'."
        )