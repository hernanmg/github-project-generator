from pathlib import Path

from gpg.config.models import ProjectConfiguration
from gpg.validation.models import ValidationResult


class ConfigurationValidator:
    """Validates the project configuration."""

    REQUIRED_FILES = (
        "project",
    )

    def validate(
        self,
        configuration: ProjectConfiguration,
    ) -> ValidationResult:

        result = ValidationResult()

        self._validate_required_files(configuration, result)
        self._validate_backlog(configuration, result)

        return result

    @staticmethod
    def _validate_required_files(
        configuration: ProjectConfiguration,
        result: ValidationResult,
    ) -> None:

        if not configuration.project.exists():
            result.add_error("Required file 'project.yaml' not found.")

    @staticmethod
    def _validate_backlog(
        configuration: ProjectConfiguration,
        result: ValidationResult,
    ) -> None:

        for file in configuration.backlog or []:
            if not isinstance(file, Path):
                result.add_error("Invalid backlog entry.")