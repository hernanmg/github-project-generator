from pathlib import Path

from gpg.assigners import FieldValueAssigner
from gpg.container import ApplicationContainer
from gpg.parser import ConfigurationParser


container = ApplicationContainer()

project = ConfigurationParser().parse(
    Path("examples/enjoy-producciones")
)

context = container.project_generator.generate(
    project,
)

assigner = FieldValueAssigner(
    container.field_value_repository,
)

assigner.assign(context)

print("Done")