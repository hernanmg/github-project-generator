from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class GitHubItem:
    id: str