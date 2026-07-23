from gpg import container
from gpg.container.application_container import ApplicationContainer


container = ApplicationContainer()
project = container.project_repository.get_project(3)

fields = container.field_repository.list_fields(project.id if project else "")

status = next(
    field
    for field in fields
    if field.name == "Status"
)

items = container.item_repository.list_items(project.id if project else "")

item = items[0]

option = status.get_option("Todo")

container.field_value_repository.update_single_select(
    project.id if project else "",
    item.id,
    status.id,
    option.id,
)