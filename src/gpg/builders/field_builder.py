from dataclasses import fields

from gpg.domain import (
    CustomField,
    Project,
)
from gpg.infrastructure.github.models import GitHubProject
from gpg.infrastructure.github.models.github_field import GitHubField
from gpg.infrastructure.github.models.github_field import GitHubField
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
    ) -> list[GitHubField]:

        fields = []

        for field in project.fields:

            fields.append(
                self._create_field(
                    github_project,
                    field,
                )
            )

        return fields

    def _create_field(
        self,
        github_project: GitHubProject,
        field: CustomField,
    ) -> GitHubField:

        match field.field_type:

            case "TEXT":
                return self._field_repository.create_text_field(
                    github_project.id,
                    field.name,
                )

            case _:
                raise NotImplementedError(
                    f"Field type '{field.field_type}' not implemented."
                )