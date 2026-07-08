from gpg.config import Environment
from gpg.infrastructure.github import (
    GitHubClient,
    GitHubContextFactory,
    GraphQLClient,
)
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories import ProjectRepository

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

repository = ProjectRepository(
    graphql,
    loader,
    context,
)

project = repository.get_project(3)

print(project)