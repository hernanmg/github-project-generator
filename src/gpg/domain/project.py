from __future__ import annotations

from dataclasses import dataclass, field

from gpg.domain.custom_field import CustomField
from gpg.domain.entity import Entity
from gpg.domain.label import Label
from gpg.domain.milestone import Milestone
from gpg.domain.phase import Phase
from gpg.domain.view import View


@dataclass(slots=True)
class Project(Entity):
    """Root entity of the domain."""

    name: str
    description: str = ""
    owner: str = ""
    repository: str = ""
    visibility: str = "private"

    phases: list[Phase] = field(default_factory=list)
    labels: list[Label] = field(default_factory=list)
    milestones: list[Milestone] = field(default_factory=list)
    fields: list[CustomField] = field(default_factory=list)
    views: list[View] = field(default_factory=list)

    def add_phase(self, phase: Phase) -> None:
        self.phases.append(phase)

    def add_label(self, label: Label) -> None:
        self.labels.append(label)

    def add_milestone(self, milestone: Milestone) -> None:
        self.milestones.append(milestone)

    def add_field(self, field: CustomField) -> None:
        self.fields.append(field)

    def add_view(self, view: View) -> None:
        self.views.append(view)