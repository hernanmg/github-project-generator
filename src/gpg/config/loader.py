from pathlib import Path

from gpg.config.exceptions import (
    ConfigurationFileNotFoundError,
    ProjectNotFoundError,
)
from gpg.config.models import ProjectConfiguration


class ConfigurationLoader:
    """Loads the project configuration file structure."""

    def load(self, project_path: Path) -> ProjectConfiguration:
        project_path = project_path.resolve()

        if not project_path.exists():
            raise ProjectNotFoundError(
                f"Project directory '{project_path}' does not exist."
            )

        if not project_path.is_dir():
            raise ProjectNotFoundError(
                f"'{project_path}' is not a directory."
            )

        project_file = project_path / "project.yaml"

        if not project_file.exists():
            raise ConfigurationFileNotFoundError(
                "Required file 'project.yaml' was not found."
            )

        return ProjectConfiguration(
            root=project_path,
            project=project_file,
            labels=self._optional_file(project_path, "labels.yaml"),
            milestones=self._optional_file(project_path, "milestones.yaml"),
            fields=self._optional_file(project_path, "fields.yaml"),
            views=self._optional_file(project_path, "views.yaml"),
            backlog=self._load_backlog(project_path),
        )

    @staticmethod
    def _optional_file(root: Path, filename: str) -> Path | None:
        file_path = root / filename
        return file_path if file_path.exists() else None

    @staticmethod
    def _load_backlog(root: Path) -> list[Path]:
        backlog_dir = root / "backlog"

        if not backlog_dir.exists():
            return []

        return sorted(backlog_dir.glob("*.yaml"))