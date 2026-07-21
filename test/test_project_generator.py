from pathlib import Path

from gpg.container import ApplicationContainer
from gpg.parser.configuration_parser import ConfigurationParser

container = ApplicationContainer()

project = ConfigurationParser().parse(
    Path("examples/enjoy-producciones")
)

github_project = container.project_generator.generate(
    project,
)

print(github_project)