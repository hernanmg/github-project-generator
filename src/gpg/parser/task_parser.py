from gpg.domain import Task
from gpg.infrastructure.yaml.models import ParsedYaml


class TaskParser:
    """Parses task definitions."""

    def parse(
        self,
        data: dict,
    ) -> Task:

        return Task(
            id=data["id"],
            name=data["name"],
            description=data.get("description", ""),
            field_values=data.get("fields", {}),
        )