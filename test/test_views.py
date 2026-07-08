from gpg.config import Environment
from gpg.infrastructure.github import (
    GitHubClient,
    GitHubContextFactory,
    GraphQLClient,
)
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories import (
    ProjectRepository,
    ViewRepository,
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

view_repository = ViewRepository(
    graphql,
    loader,
    context,
)

project = project_repository.get_project(1)

views = view_repository.list_views(
    project.id if project is not None else "",
)

for view in views:
    print(view)

view = view_repository.create_view(
    project.id if project is not None else "",
    "Backlog",
    "TABLE",
)

print(view)