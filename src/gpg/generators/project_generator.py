from gpg.assigners.field_value_assigner import FieldValueAssigner
from gpg.builders import (
    FieldBuilder,
    ItemBuilder,
    ProjectBuilder,
    ViewBuilder,
)
from gpg.domain import Project
from gpg.generation import GenerationContext

class ProjectGenerator:
    """Generates a GitHub Project from a domain project."""

    def __init__(
        self,
        project_builder: ProjectBuilder,
        field_builder: FieldBuilder,
        view_builder: ViewBuilder,
        item_builder: ItemBuilder,
        field_value_assigner: FieldValueAssigner,
        
    ) -> None:

        self._project_builder = project_builder

        self._field_builder = field_builder

        self._view_builder = view_builder

        self._item_builder = item_builder
        self._field_value_assigner = field_value_assigner
        

    def generate(
        self,
        project: Project,
    ) -> GenerationContext:

        context = GenerationContext(
            project=project,
        )

        self._project_builder.build(context)

        self._field_builder.build(context)

        # self._view_builder.build(context)

        self._item_builder.build(context)

        self._field_value_assigner.assign(context)

        return context