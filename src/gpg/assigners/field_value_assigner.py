from gpg.domain import (
    Epic,
    Feature,
    Phase,
    Project,
    Task,
)
from gpg.generation import GenerationContext
from gpg.infrastructure.github.models.github_field import GitHubField
from gpg.infrastructure.github.models.github_item import GitHubItem
from gpg.repositories import FieldValueRepository


class FieldValueAssigner:
    """Assigns field values to GitHub items."""

    def __init__(
        self,
        repository: FieldValueRepository,
    ) -> None:

        self._repository = repository

    def assign(
        self,
        context: GenerationContext,
    ) -> None:

        for phase in context.project.phases:
            self._assign_phase(
                context,
                phase,
            )

    def _assign_phase(
        self,
        context: GenerationContext,
        phase: Phase,
    ) -> None:

        for epic in phase.epics:
            self._assign_epic(
                context,
                epic,
            )

    def _assign_epic(
        self,
        context: GenerationContext,
        epic: Epic,
    ) -> None:

        for feature in epic.features:
            self._assign_feature(
                context,
                feature,
            )

    def _assign_feature(
        self,
        context: GenerationContext,
        feature: Feature,
    ) -> None:

        for task in feature.tasks:
            self._assign_task(
                context,
                task,
            )

    def _assign_task(
        self,
        context: GenerationContext,
        task: Task,
    ) -> None:

        print(task.name)
        print(task.field_values)

        github_item = context.get_item(task)
        
        for field_name, value in task.field_values.items():

            github_field = context.get_field(field_name)

            self._assign_field(
                context,
                github_item,
                github_field,
                value,
            )

    def _assign_status(
        self,
        context: GenerationContext,
        github_item: GitHubItem,
        task: Task,
    ) -> None:

        status_field = context.get_field("Status")

        option = next(
            option
            for option in status_field.options
            if option.name == task.status
        )

        self._repository.update_single_select(
            project_id=context.github_project.id if context.github_project else "",
            item_id=github_item.id,
            field_id=status_field.id,
            option_id=option.id,
        )

    def _assign_field(
        self,
        context: GenerationContext,
        github_item: GitHubItem,
        github_field: GitHubField,
        value: str,
    ) -> None:
        
       if github_field.data_type == "SINGLE_SELECT":

            option = next(
                option
                for option in github_field.options
                if option.name == value
            )

            self._repository.update_single_select(
                project_id=context.github_project.id if context.github_project else "",
                item_id=github_item.id,
                field_id=github_field.id,
                option_id=option.id,
            ) 