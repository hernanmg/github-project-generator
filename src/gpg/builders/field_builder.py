from gpg.domain import (
    CustomField,
    Project,
)
from gpg.infrastructure.github.models import GitHubProject
from gpg.repositories import FieldRepository


class FieldBuilder:
    """Builds GitHub project fields."""

    def __init__(
        self,
        field_repository: FieldRepository,
    ) -> None:

        self._field_repository = field_repository

    def build(
        self,
        github_project: GitHubProject,
        project: Project,
    ) -> None:

        for field in project.fields:
            self._create_field(
                github_project,
                field,
            )

    def _create_field(
        self,
        github_project: GitHubProject,
        field: CustomField,
    ) -> None:

        match field.field_type:

            case "TEXT":
                self._field_repository.create_text_field(
                    github_project.id,
                    field.name,
                )

            case _:
                raise NotImplementedError(
                    f"Field type '{field.field_type}' not implemented."
                )