from gpg.container import ApplicationContainer

container = ApplicationContainer()

project = container.project_repository.get_project(1)

field = container.field_repository.create_text_field(
    project.id if project is not None else "",
    "Sprint",
)

item = container.item_repository.create_draft_issue(
    project.id if project is not None else "",
    "Nueva tarea",
)

container.field_value_repository.update_text(
    project.id if project is not None else "",
    item.id,
    field.id,
    "Sprint 1",
)