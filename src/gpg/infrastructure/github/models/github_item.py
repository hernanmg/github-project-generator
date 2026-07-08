from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class GitHubItem:
    id: str
    type: str
    title: str | None = None
    body: str | None = None