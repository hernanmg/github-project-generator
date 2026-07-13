from gpg.container import ApplicationContainer

container = ApplicationContainer()

project = container.project_repository.get_project(3)

item = container.item_repository.create_draft_issue(
    project.id if project is not None else "",
    "Implementar autenticación JWT",
    "Crear el módulo de autenticación utilizando JWT y Refresh Tokens.",
)

print(item)

print()

for item in container.item_repository.list_items(project.id if project is not None else ""):
    print(item)