from gpg.infrastructure.yaml.models import ParsedYaml
from gpg.parser.models import ProjectDto


class ProjectParser:
    """Parses project.yaml into a ProjectDto."""

    def parse(self, yaml: ParsedYaml) -> ProjectDto:
        data = yaml.data

        return ProjectDto(
            name=data["name"],
            description=data.get("description", ""),
            owner=data.get("owner", ""),
            repository=data.get("repository", ""),
            visibility=data.get("visibility", "private"),
        )