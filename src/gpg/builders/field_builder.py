
from dataclasses import field

from gpg.domain import (
    CustomField,
)
from gpg.generation.generation_context import GenerationContext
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
        
        github_fields = self._field_repository.list_fields(
            context.github_project.id if context.github_project is not None else "",
        )
        for github_field in github_fields:
            context.register_field(github_field)
    
        for field in context.project.fields:
            print("Creating:", field.name)
            if context.has_field(field.name):
                print("Field already exists:", field.name)
                continue

            github_field = self._create_field(
                context,
                field,
            )

            context.register_field(
                github_field,
            )
            print("Created:", github_field.name)



    def _create_field(
        self,
        context: GenerationContext,
        field: CustomField,
    ) -> GitHubField:

        project_id = (
            context.github_project.id
            if context.github_project is not None
            else ""
        )

        match field.field_type.upper():

            case "TEXT":
                return self._field_repository.create_text_field(
                    project_id,
                    field.name,
                )

            case "NUMBER":
                return self._field_repository.create_number_field(
                    project_id,
                    field.name,
                )

            case "DATE":
                return self._field_repository.create_date_field(
                    project_id,
                    field.name,
                )

            case "SINGLE_SELECT":
                return self._field_repository.create_single_select_field(
                    project_id,
                    field.name,
                    field.options,
                )

            case _:
                raise NotImplementedError(
                    f"Field type '{field.field_type}' not implemented."
                )