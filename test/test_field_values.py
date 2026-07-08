from gpg.config import Environment
from gpg.infrastructure.github import (
    GitHubClient,
    GitHubContextFactory,
    GraphQLClient,
)
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories import (
    FieldRepository,
    FieldValueRepository,
    ItemRepository,
    ProjectRepository,
)

environment = Environment()

client = GitHubClient(
    environment.github_settings,
)

graphql = GraphQLClient(client)

loader = QueryLoader()

context = GitHubContextFactory(
    graphql,
    loader,
).create()

project_repository = ProjectRepository(
    graphql,
    loader,
    context,
)

field_repository = FieldRepository(
    graphql,
    loader,
    context,
)

item_repository = ItemRepository(
    graphql,
    loader,
    context,
)

field_value_repository = FieldValueRepository(
    graphql,
    loader,
    context,
)

project = project_repository.get_project(1)

field = next(
    field
    for field in field_repository.list_fields(project.id if project is not None else "")
    if field.name == "Sprint"
)

item = item_repository.create_draft_issue(
    project.id if project is not None else "",
    "Actualizar documentación",
)

field_value_repository.update_text(
    project.id if project is not None else "",
    item.id,
    field.id,
    "Sprint 1",
)

print("Campo actualizado correctamente.")