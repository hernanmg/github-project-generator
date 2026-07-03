from rich.console import Console

from gpg.planner import ExecutionPlan

console = Console()


class Reporter:
    """Displays execution plans."""

    def show(self, plan: ExecutionPlan) -> None:
        if plan.is_empty:
            console.print(
                "[green]✓ No changes detected.[/green]"
            )
            return

        for action in plan.actions:
            console.print(
                f"[cyan]{action.action.value:<10}[/cyan]"
                f"{action.resource:<15}"
                f"{action.identifier}"
            )