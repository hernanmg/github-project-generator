from gpg.domain.milestone import Milestone
from gpg.infrastructure.yaml.models import ParsedYaml


class MilestonesParser:
    """Parses milestones.yaml into Milestone objects."""

    def parse(self, yaml: ParsedYaml) -> list[Milestone]:
        milestones: list[Milestone] = []

        for item in yaml.data.get("milestones", []):
            milestones.append(
                Milestone(
                    id=item["id"],
                    title=item["title"],
                    description=item.get("description", ""),
                )
            )

        return milestones