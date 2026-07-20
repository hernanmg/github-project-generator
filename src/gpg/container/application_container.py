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
    ViewRepository,
)
from gpg.builders import ProjectBuilder


class ApplicationContainer:

    def __init__(self) -> None:

        environment = Environment()

        settings = environment.github_settings

        client = GitHubClient(settings)

        graphql = GraphQLClient(client)

        loader = QueryLoader()

        context = GitHubContextFactory(
            graphql,
            loader,
        ).create()

        self.project_repository = ProjectRepository(
            graphql,
            loader,
            context,
        )

        self.field_repository = FieldRepository(
            graphql,
            loader,
            context,
        )

        self.field_value_repository = FieldValueRepository(
            graphql,
            loader,
            context,
        )

        self.view_repository = ViewRepository(
            graphql,
            loader,
            context,
        )

        self.item_repository = ItemRepository(
            graphql,
            loader,
            context,
        )

        self.project_builder = ProjectBuilder(
            self.project_repository,
        )