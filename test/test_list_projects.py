from gpg.config import Environment
from gpg.infrastructure.github import GitHubClient, GraphQLClient,GitHubContextFactory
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

repository =  ProjectRepository(
    graphql,
    loader,
    context,
)

for project in repository.list_projects():
    print(project)