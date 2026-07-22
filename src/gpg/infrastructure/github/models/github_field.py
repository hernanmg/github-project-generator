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