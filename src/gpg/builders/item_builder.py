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
            task,
            github_item,
        )

    def _create_epic(
        self,
        github_project: GitHubProject,
        epic: Epic,
    ) -> list[GitHubItem]:

        items: list[GitHubItem] = []

        epic_item = self._item_repository.create_draft_issue(
            project_id=github_project.id,
            title=epic.name,
        )

        items.append(epic_item)

        for feature in epic.features:
            items.extend(
                self._create_feature(
                    github_project,
                    feature,
                )
            )

        return items

    def _create_feature(
        self,
        github_project: GitHubProject,
        feature: Feature,
    ) -> list[GitHubItem]:

        feature_item = self._item_repository.create_draft_issue(
            project_id=github_project.id,
            title=feature.name,
        )

        return [
            feature_item,
        ]


    def _create_task(
        self,
        github_project: GitHubProject,
        task: Task,
    ) -> list[GitHubItem]:

        task_item = self._item_repository.create_draft_issue(
            project_id=github_project.id,
            title=task.name,
        )

        return [
            task_item,
        ]