from gpg.domain.project import Project
from gpg.infrastructure.yaml.models import ParsedYaml


class ProjectParser:
    """Parses project.yaml into a Project."""

    def parse(self, yaml: ParsedYaml) -> Project:
        data = yaml.data

        return Project(
            id=data["id"],
            name=data["name"],
            description=data.get("description", ""),
            owner=data.get("owner", ""),
            repository=data.get("repository", ""),
            visibility=data.get("visibility", "private"),
            phases=data.get("phases", []),
            labels=data.get("labels", []),
            milestones=data.get("milestones", []),
            fields=data.get("custom_fields", []),
            views=data.get("views", []),
        )