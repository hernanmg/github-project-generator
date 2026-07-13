from gpg.container import ApplicationContainer

container = ApplicationContainer()

project = container.project_repository.get_project(3)

fields = container.field_repository.list_fields(
    project.id if project is not None else ""
)

for field in fields:
    print(field)