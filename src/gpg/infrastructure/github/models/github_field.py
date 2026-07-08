from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class GitHubField:
    id: str
    name: str
    data_type: str