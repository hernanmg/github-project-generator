from dataclasses import dataclass, field

from gpg.domain import Project
from gpg.infrastructure.github.models import GitHubProject
from gpg.infrastructure.github.models.github_field import GitHubField
from gpg.infrastructure.github.models.github_item import GitHubItem
from gpg.infrastructure.github.models.github_view import GitHubView

from .generation_index import GenerationIndex

class GenerationContext:

    def __init__(
            self,
            project: Project,
        ) -> None:

            self.project = project

            self.github_project: GitHubProject | None = None

            self.index = GenerationIndex()

    def register_item(
        self,
        domain_object: object,
        github_item: GitHubItem,
        ) -> None:

        self.index.items[id(domain_object)] = github_item

    def get_item(
        self,
        domain_object: object,
        ) -> GitHubItem:

        return self.index.items[id(domain_object)]
    

    def register_field(
        self,
        field: GitHubField,
    ) -> None:

        self.index.fields[field.name] = field

    def get_field(
        self,
        name: str,
    ) -> GitHubField:

        return self.index.fields[name]
    
    def register_view(
        self,
        view: GitHubView,
    ) -> None:

        self.index.views[view.name] = view

    def get_view(
        self,
        name: str,
    ) -> GitHubView:

        return self.index.views[name]