from gpg.container import ApplicationContainer

container = ApplicationContainer()

project = container.project_repository.get_project(3)

views = container.view_repository.list_views(
    project.id if project is not None else "",
)

for view in views:
    print(view)

view = container.view_repository.create_view(
    project.id if project is not None else "",
    "Backlog",
    "TABLE",
)

print(view)