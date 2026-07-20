from pathlib import Path

from gpg.container import ApplicationContainer
from gpg.infrastructure.yaml import YamlParser
from gpg.parser.project_parser import ProjectParser

container = ApplicationContainer()

yaml = YamlParser().parse(
    Path("examples/enjoy-producciones/project.yaml")
)

project = ProjectParser().parse(yaml)

github_project = container.project_builder.build(
    project,
)

print(github_project)