from gpg.config import Environment
from gpg.infrastructure.github import (
    GitHubClient,
    GitHubContextFactory,
    GraphQLClient,
)
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories import ProjectRepository

environment = Environment()

settings = environment.github_settings

client = GitHubClient(settings)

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

project = repository.create_project(
    "GPG Context Test"
)

print(project)