from gpg.infrastructure.yaml.models import ParsedYaml
from gpg.parser.models import (
    EpicDto,
    FeatureDto,
    PhaseDto,
    TaskDto,
)


class BacklogParser:
    """Parses backlog YAML files into PhaseDto objects."""

    def parse(self, yaml: ParsedYaml) -> PhaseDto:
        data = yaml.data

        phase = PhaseDto(
            id=data["id"],
            name=data["name"],
            description=data.get("description", ""),
        )

        for epic_data in data.get("epics", []):

            epic = EpicDto(
                id=epic_data["id"],
                name=epic_data["name"],
                description=epic_data.get("description", ""),
            )

            for feature_data in epic_data.get("features", []):

                feature = FeatureDto(
                    id=feature_data["id"],
                    name=feature_data["name"],
                    description=feature_data.get(
                        "description",
                        "",
                    ),
                )

                for task_data in feature_data.get("tasks", []):

                    feature.tasks.append(
                        TaskDto(
                            id=task_data["id"],
                            name=task_data["name"],
                            description=task_data.get(
                                "description",
                                "",
                            ),
                        )
                    )

                epic.features.append(feature)

            phase.epics.append(epic)

        return phase