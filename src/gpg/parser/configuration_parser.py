from pathlib import Path

from gpg.infrastructure.yaml import YamlParser
from gpg.parser.backlog_parser import BacklogParser
from gpg.parser.fields_parser import FieldsParser
from gpg.parser.labels_parser import LabelsParser
from gpg.parser.milestones_parser import MilestonesParser
from gpg.parser.models import ParsedConfiguration
from gpg.parser.project_parser import ProjectParser
from gpg.parser.views_parser import ViewsParser


class ConfigurationParser:
    """Parses an entire project configuration."""

    def __init__(self) -> None:
        self.yaml_parser = YamlParser()

        self.project_parser = ProjectParser()
        self.labels_parser = LabelsParser()
        self.milestones_parser = MilestonesParser()
        self.fields_parser = FieldsParser()
        self.views_parser = ViewsParser()
        self.backlog_parser = BacklogParser()

    def parse(self, project_directory: Path) -> ParsedConfiguration:

        project = self.project_parser.parse(
            self.yaml_parser.parse(
                project_directory / "project.yaml"
            )
        )

        labels = self.labels_parser.parse(
            self.yaml_parser.parse(
                project_directory / "labels.yaml"
            )
        )

        milestones = self.milestones_parser.parse(
            self.yaml_parser.parse(
                project_directory / "milestones.yaml"
            )
        )

        fields = self.fields_parser.parse(
            self.yaml_parser.parse(
                project_directory / "fields.yaml"
            )
        )

        views = self.views_parser.parse(
            self.yaml_parser.parse(
                project_directory / "views.yaml"
            )
        )

        phases = []

        backlog_directory = project_directory / "backlog"

        for file in sorted(backlog_directory.glob("*.yaml")):
            phases.append(
                self.backlog_parser.parse(
                    self.yaml_parser.parse(file)
                )
            )

        return ParsedConfiguration(
            project=project,
            labels=labels,
            milestones=milestones,
            fields=fields,
            views=views,
            phases=phases,
        )