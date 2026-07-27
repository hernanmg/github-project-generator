from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class GitHubProject:
    id: str
    number: int
    title: str
  #  description: str | None
  #  closed: bool