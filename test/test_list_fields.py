from gpg.config import Environment
from gpg.infrastructure.github import (
    GitHubClient,
    GitHubContextFactory,
    GraphQLClient,
)
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories import (
    FieldRepository,
    ProjectRepository,
)

environment = Environment()

client = GitHubClient(
    environment.github_settings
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

project = project_repository.get_project(3)

assert project is not None
fields = field_repository.list_fields(
    project["id"]
)

for field in fields:
    print(field)