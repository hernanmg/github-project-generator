from gpg.container import ApplicationContainer

container = ApplicationContainer()

project = container.project_repository.get_project(3)

assert project is not None
field = container.field_repository.create_text_field(
    project.id if project is not None else "",
    "Sprint",
)

print(field)