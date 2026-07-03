from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True, frozen=True)
class ProjectConfiguration:
    root: Path
    project: Path
    labels: Path | None = None
    milestones: Path | None = None
    fields: Path | None = None
    views: Path | None = None
    backlog: list[Path] | None = None