from gpg.domain import (
    Epic,
    Feature,
    Phase,
    Project,
    Task,
)
from gpg.infrastructure.github.models import GitHubProject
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
        github_project: GitHubProject,
        project: Project,
    ) -> None:

        for phase in project.phases:
            self._create_phase(
                github_project,
                phase,
            )

    def _create_phase(
        self,
        github_project: GitHubProject,
        phase: Phase,
    ) -> None:

        self._item_repository.create_draft_issue(
            project_id=github_project.id,
            title=phase.name,
        )

        for epic in phase.epics:
            self._create_epic(
                github_project,
                epic,
            )

    def _create_epic(
        self,
        github_project: GitHubProject,
        epic: Epic,
    ) -> None:

        self._item_repository.create_draft_issue(
            project_id=github_project.id,
            title=epic.name,
        )

        for feature in epic.features:
            self._create_feature(
                github_project,
                feature,
            )

    def _create_feature(
        self,
        github_project: GitHubProject,
        feature: Feature,
    ) -> None:

        self._item_repository.create_draft_issue(
            project_id=github_project.id,
            title=feature.name,
        )

        for task in feature.tasks:
            self._create_task(
                github_project,
                task,
            )

    def _create_task(
        self,
        github_project: GitHubProject,
        task: Task,
    ) -> None:

        self._item_repository.create_draft_issue(
            project_id=github_project.id,
            title=task.name,
        )