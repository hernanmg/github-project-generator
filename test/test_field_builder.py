from pathlib import Path

from gpg.builders import FieldBuilder
from gpg.container import ApplicationContainer
from gpg.parser.configuration_parser import ConfigurationParser

container = ApplicationContainer()

project = ConfigurationParser().parse(
    Path("examples/enjoy-producciones")
)

github_project = container.project_repository.create_project(
    project.name,
)

container.field_builder.build(
    github_project,
    project,
)

print("Fields created.")