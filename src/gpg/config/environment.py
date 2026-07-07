import os
from pathlib import Path

from dotenv import load_dotenv

from gpg.config.settings import GitHubSettings


class Environment:
    """Loads application configuration from environment variables."""

    def __init__(self) -> None:
        load_dotenv(Path(".env"))

    @property
    def github_settings(self) -> GitHubSettings:
        token = os.getenv("GPG_GITHUB_TOKEN")

        if not token:
            raise ValueError(
                "Environment variable GPG_GITHUB_TOKEN not found."
            )

        return GitHubSettings(token=token)