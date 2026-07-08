from gpg.config import Environment
from gpg.infrastructure.github import (
    GitHubClient,
    GitHubContextFactory,
    GraphQLClient,
)
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories import (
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

item_repository = ItemRepository(
    graphql,
    loader,
    context,
)

project = project_repository.get_project(3)

item = item_repository.create_draft_issue(
    project.id if project is not None else "",
    "Implementar autenticación JWT",
    "Crear el módulo de autenticación utilizando JWT y Refresh Tokens.",
)

print(item)

print()

for item in item_repository.list_items(project.id if project is not None else ""):
    print(item)