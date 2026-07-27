from gpg.builders import (
    FieldBuilder,
    ProjectBuilder,
    ViewBuilder,
    ItemBuilder
)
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
from gpg.generators import ProjectGenerator
from gpg.assigners import FieldValueAssigner

class ApplicationContainer:

    def __init__(self) -> None:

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
        
        self.field_builder = FieldBuilder(
            self.field_repository,
        )

        self.project_builder = ProjectBuilder(
            self.project_repository,
        )

        self.view_builder = ViewBuilder(
            self.view_repository,
        )

        self.item_builder = ItemBuilder(
            self.item_repository,
        )
        self.field_value_assigner = FieldValueAssigner(
            self.field_value_repository,
        )
        
        self.project_generator = ProjectGenerator(
            self.project_builder,
            self.field_builder,
            self.view_builder,
            self.item_builder,
            self.field_value_assigner
        )

