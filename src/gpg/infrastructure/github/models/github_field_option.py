from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class GitHubFieldOption:
    """GitHub Project single select field option."""

    id: str

    name: str