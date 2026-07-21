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
            self._build_phase(
                github_project,
                phase,
            )

    def _build_phase(
        self,
        github_project: GitHubProject,
        phase: Phase,
    ) -> None:

        for epic in phase.epics:
            self._build_epic(
                github_project,
                epic,
            )

    def _build_epic(
        self,
        github_project: GitHubProject,
        epic: Epic,
    ) -> None:

        for feature in epic.features:
            self._build_feature(
                github_project,
                feature,
            )

    def _build_feature(
        self,
        github_project: GitHubProject,
        feature: Feature,
    ) -> None:

        for task in feature.tasks:
            self._build_task(
                github_project,
                task,
            )

    def _build_task(
        self,
        github_project: GitHubProject,
        task: Task,
    ) -> None:

        self._item_repository.create_draft_issue(
            project_id=github_project.id,
            title=task.name,
        )