from pathlib import Path

from gpg.assigners import FieldValueAssigner
from gpg.container import ApplicationContainer
from gpg.parser import ConfigurationParser


container = ApplicationContainer()

configuration = ConfigurationParser().parse(
    Path("examples/demo")
)

context = container.project_generator.generate(
    configuration.project,
)

assigner = FieldValueAssigner(
    container.field_value_repository,
)

assigner.assign(context)

print("Done")