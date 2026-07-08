from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class GitHubView:
    id: str
    name: str
    layout: str