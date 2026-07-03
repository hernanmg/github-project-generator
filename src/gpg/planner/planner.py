from gpg.planner.models import ExecutionPlan


class Planner:
    """Creates an execution plan."""

    def plan(self) -> ExecutionPlan:
        return ExecutionPlan()