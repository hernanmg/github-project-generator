from dataclasses import fields

from matplotlib.style import context

from gpg.domain import (
    CustomField,
    Project,
)
from gpg.generation.generation_context import GenerationContext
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
        context: GenerationContext,
    ) -> None:

        for field in context.project.fields:

            github_field = self._create_field(
                context,
                field,
            )

            context.github_fields.append(
                github_field,
            )

    def _create_field(
        self,
        context: GenerationContext,
        field: CustomField,
    ) -> GitHubField:

        match field.field_type:

            case "TEXT":
                return self._field_repository.create_text_field(
                    context.github_project.id if context.github_project is not None else "",
                    field.name,
                )

            case _:
                raise NotImplementedError(
                    f"Field type '{field.field_type}' not implemented."
                )