from gpg.domain.epic import Epic
from gpg.domain.feature import Feature
from gpg.domain.phase import Phase
from gpg.domain.task import Task
from gpg.infrastructure.yaml.models import ParsedYaml


class BacklogParser:
    """Parses backlog YAML files into PhaseDto objects."""

    def parse(self, yaml: ParsedYaml) -> Phase:
        data = yaml.data

        phase = Phase(
            id=data["id"],
            name=data["name"],
            description=data.get("description", ""),
        )

        for epic_data in data.get("epics", []):

            epic = Epic(
                id=epic_data["id"],
                name=epic_data["name"],
                description=epic_data.get("description", ""),
            )

            for feature_data in epic_data.get("features", []):

                feature = Feature(
                    id=feature_data["id"],
                    name=feature_data["name"],
                    description=feature_data.get(
                        "description",
                        "",
                    ),
                )

                for task_data in feature_data.get("tasks", []):

                    feature.tasks.append(
                        Task(
                            id=task_data["id"],
                            name=task_data["name"],
                            description=task_data.get(
                                "description",
                                "",
                            ),
                            status=task_data.get("status", "Todo"),
                        )
                    )

                epic.features.append(feature)

            phase.epics.append(epic)

        return phase