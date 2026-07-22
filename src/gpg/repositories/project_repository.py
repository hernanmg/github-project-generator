from typing import Any

from gpg.infrastructure.github import GraphQLClient
from gpg.infrastructure.github.context import GitHubContext
from gpg.infrastructure.github.models.github_project import GitHubProject
from gpg.infrastructure.github.query_loader import QueryLoader
from gpg.repositories.base_repository import BaseRepository
from gpg.infrastructure.github.mappers import GitHubProjectMapper

class ProjectRepository(BaseRepository):

    def __init__(
        self,
        graphql: GraphQLClient,
        loader: QueryLoader,
        context: GitHubContext,
    ) -> None:

        super().__init__(
            graphql,
            loader,
            context,
        )


    def list_projects(
        self,
    ) -> list[GitHubProject]:

        data = self.query(
            "list_projects.graphql"
        )

        return [
                GitHubProjectMapper.from_graphql(project)
                for project in data["viewer"]["projectsV2"]["nodes"]
            ]    

    def create_project(
        self,
        title: str,
    ) -> GitHubProject:

        data = self.mutation(
            "create_project.graphql",
            {
                "ownerId": self._context.viewer_id,
                "title": title,
            },
        )

        graphql_project = data["createProjectV2"]["projectV2"]

        return GitHubProjectMapper.from_graphql(
            graphql_project,
        )   


    def get_project(
        self,
        number: int,
    ) -> GitHubProject  | None:

        data = self.query(
            "get_project.graphql",
            {
                "owner": self._context.viewer_login,
                "number": number,
            },
        )

        project = data["user"]["projectV2"]

        if project is None:
                return None
       
        return GitHubProjectMapper.from_graphql(project)