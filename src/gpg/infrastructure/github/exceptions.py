class GitHubError(Exception):
    """Base GitHub exception."""


class GitHubAuthenticationError(GitHubError):
    """Authentication failed."""


class GitHubRequestError(GitHubError):
    """GitHub request failed."""