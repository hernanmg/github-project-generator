from dataclasses import dataclass, field
from enum import Enum


class ActionType(str, Enum):
    CREATE = "CREATE"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    NO_CHANGE = "NO_CHANGE"


@dataclass(slots=True, frozen=True)
class PlanAction:
    action: ActionType
    resource: str
    identifier: str
    description: str


@dataclass(slots=True)
class ExecutionPlan:
    actions: list[PlanAction] = field(default_factory=list)

    def add(self, action: PlanAction) -> None:
        self.actions.append(action)

    @property
    def is_empty(self) -> bool:
        return len(self.actions) == 0