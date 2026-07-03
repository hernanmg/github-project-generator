class ConfigurationError(Exception):
    """Base exception for configuration errors."""


class ProjectNotFoundError(ConfigurationError):
    """Raised when the project directory does not exist."""


class ConfigurationFileNotFoundError(ConfigurationError):
    """Raised when project.yaml cannot be found."""


class InvalidProjectStructureError(ConfigurationError):
    """Raised when the project structure is invalid."""