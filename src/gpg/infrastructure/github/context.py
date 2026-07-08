from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class GitHubContext:
    """Authenticated GitHub context."""

    viewer_id: str

    viewer_login: str