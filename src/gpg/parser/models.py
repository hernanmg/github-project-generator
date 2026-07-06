from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ProjectDto:
    name: str
    description: str = ""
    owner: str = ""
    repository: str = ""
    visibility: str = "private"


@dataclass(slots=True)
class LabelDto:
    id: str
    name: str
    color: str


@dataclass(slots=True)
class MilestoneDto:
    id: str
    title: str
    description: str = ""


@dataclass(slots=True)
class CustomFieldDto:
    id: str
    name: str
    field_type: str


@dataclass(slots=True)
class ViewDto:
    id: str
    name: str
    layout: str


@dataclass(slots=True)
class TaskDto:
    id: str
    name: str
    description: str = ""


@dataclass(slots=True)
class FeatureDto:
    id: str
    name: str
    description: str = ""
    tasks: list[TaskDto] = field(default_factory=list)


@dataclass(slots=True)
class EpicDto:
    id: str
    name: str
    description: str = ""
    features: list[FeatureDto] = field(default_factory=list)


@dataclass(slots=True)
class PhaseDto:
    id: str
    name: str
    description: str = ""
    epics: list[EpicDto] = field(default_factory=list)


@dataclass(slots=True)
class ParsedConfiguration:
    project: ProjectDto

    labels: list[LabelDto] = field(default_factory=list)

    milestones: list[MilestoneDto] = field(default_factory=list)

    fields: list[CustomFieldDto] = field(default_factory=list)

    views: list[ViewDto] = field(default_factory=list)

    phases: list[PhaseDto] = field(default_factory=list)