from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class GitHubSettings:
    """GitHub client configuration."""

    token: str

    api_url: str = "https://api.github.com"

    api_version: str = "2022-11-28"