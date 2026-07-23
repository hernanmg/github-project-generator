from gpg.domain import (
    Epic,
    Feature,
    Phase,
    Project,
    Task,
    task,
)
from gpg.generation.generation_context import GenerationContext
from gpg.infrastructure.github import context
from gpg.infrastructure.github.models import GitHubProject
from gpg.infrastructure.github.models import github_item
from gpg.infrastructure.github.models.github_item import GitHubItem
from gpg.repositories import ItemRepository


class ItemBuilder:
    """Builds GitHub project items."""

    def __init__(
        self,
        item_repository: ItemRepository,
    ) -> None:

        self._item_repository = item_repository

    def build(
        self,
        context: GenerationContext,
    ) -> None:

        for phase in context.project.phases:

            self._create_phase(
                context,
                phase,
            )

    def _create_phase(
        self,
        context: GenerationContext,
        phase: Phase,
    ) -> None:

        github_item = self._item_repository.create_draft_issue(
        project_id=context.github_project.id if context.github_project is not None else "",
        title=phase.name,
        )

        context.register_item(
            phase,
            github_item,
        )
        for epic in phase.epics:
            self._create_epic(
            context,
            epic,
        )

    def _create_epic(
        self,
        context: GenerationContext,
        epic: Epic,
    ) -> None:


        epic_item = self._item_repository.create_draft_issue(
            project_id=context.github_project.id if context.github_project is not None else "",
            title=epic.name,
        )

        context.register_item(
            epic,
            epic_item,
        )
        
        for feature in epic.features:
            self._create_feature(
                    context,
                    feature,
                )     


    def _create_feature(
        self,
        context: GenerationContext,
        feature: Feature,
    ) -> None:

        feature_item = self._item_repository.create_draft_issue(
            project_id=context.github_project.id if context.github_project is not None else "",
            title=feature.name,
        )

        context.register_item(
            feature,
            feature_item,
        )
        
        for task in feature.tasks:
            self._create_task(
                context,
                task,
            )

    def _create_task(
        self,
        context: GenerationContext,
        task: Task,
    ) -> None:

        task_item = self._item_repository.create_draft_issue(
            project_id=context.github_project.id if context.github_project is not None else "",
            title=task.name,
        )

        context.register_item(
            task,
            task_item,
        )