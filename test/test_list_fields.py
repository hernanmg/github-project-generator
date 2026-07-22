from gpg.container import ApplicationContainer

container = ApplicationContainer()

project = container.project_repository.get_project(3)

fields = container.field_repository.list_fields(project.id if project else "")

status = next(
    f
    for f in fields
    if f.name == "Status"
)

print(status.options)