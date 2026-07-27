from pathlib import Path

from gpg.domain import Project
from gpg.infrastructure.yaml import YamlParser
from gpg.parser.backlog_parser import BacklogParser
from gpg.parser.fields_parser import FieldsParser
from gpg.parser.labels_parser import LabelsParser
from gpg.parser.milestones_parser import MilestonesParser
from gpg.parser.project_parser import ProjectParser
from gpg.parser.views_parser import ViewsParser


class ConfigurationParser:

    def __init__(self) -> None:

        self.yaml_parser = YamlParser()

        self.project_parser = ProjectParser()

        self.labels_parser = LabelsParser()

        self.milestones_parser = MilestonesParser()

        self.fields_parser = FieldsParser()

        self.views_parser = ViewsParser()

        self.backlog_parser = BacklogParser()

    def parse(
        self,
        project_directory: Path,
    ) -> Project:

        project = self.project_parser.parse(
            self.yaml_parser.parse(
                project_directory / "project.yaml"
            )
        )

        project.labels = self.labels_parser.parse(
            self.yaml_parser.parse(
                project_directory / "labels.yaml"
            )
        )

        project.milestones = self.milestones_parser.parse(
            self.yaml_parser.parse(
                project_directory / "milestones.yaml"
            )
        )

        project.fields = self.fields_parser.parse(
            self.yaml_parser.parse(
                project_directory / "fields.yaml"
            )
        )

        project.views = self.views_parser.parse(
            self.yaml_parser.parse(
                project_directory / "task.yaml"
            )
        )

        project.views = self.views_parser.parse(
            self.yaml_parser.parse(
                project_directory / "views.yaml"
            )
        )

        backlog_directory = project_directory / "backlog"

        for file in sorted(backlog_directory.glob("*.yaml")):

            project.phases.append(
                self.backlog_parser.parse(
                    self.yaml_parser.parse(file)
                )
            )

        return project