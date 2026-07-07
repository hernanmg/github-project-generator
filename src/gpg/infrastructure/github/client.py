from requests import Response, Session

from gpg.config import GitHubSettings
from gpg.infrastructure.github.exceptions import (
    GitHubAuthenticationError,
    GitHubRequestError,
)


class GitHubClient:
    """Base GitHub REST client."""

    def __init__(
        self,
        settings: GitHubSettings,
    ) -> None:

        self._settings = settings

        self._session = Session()

        self._session.headers.update(
            {
                "Authorization": f"Bearer {settings.token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": settings.api_version,
            }
        )

    @property
    def base_url(self) -> str:
        return self._settings.api_url
    
    def get(self, endpoint: str) -> Response:
        response = self._session.get(
            f"{self.base_url}{endpoint}"
        )

        self._raise_for_status(response)

        return response

    def post(
        self,
        endpoint: str,
        json: dict | None = None,
    ) -> Response:

        response = self._session.post(
            f"{self.base_url}{endpoint}",
            json=json,
        )

        self._raise_for_status(response)

        return response

    @staticmethod
    def _raise_for_status(
        response: Response,
    ) -> None:

        if response.status_code == 401:
            raise GitHubAuthenticationError(
                "Authentication failed."
            )

        if response.status_code >= 400:
            raise GitHubRequestError(
                f"GitHub API returned {response.status_code}: "
                f"{response.text}"
            )