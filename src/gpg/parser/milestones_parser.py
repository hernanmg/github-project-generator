from gpg.infrastructure.yaml.models import ParsedYaml
from gpg.parser.models import MilestoneDto


class MilestonesParser:
    """Parses milestones.yaml into MilestoneDto objects."""

    def parse(self, yaml: ParsedYaml) -> list[MilestoneDto]:
        milestones: list[MilestoneDto] = []

        for item in yaml.data.get("milestones", []):
            milestones.append(
                MilestoneDto(
                    id=item["id"],
                    title=item["title"],
                    description=item.get("description", ""),
                )
            )

        return milestones