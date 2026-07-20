from gpg.domain.label import Label
from gpg.infrastructure.yaml.models import ParsedYaml


class LabelsParser:
    """Parses labels.yaml into Label objects."""

    def parse(self, yaml: ParsedYaml) -> list[Label]:
        labels: list[Label] = []

        for item in yaml.data.get("labels", []):
            labels.append(
                Label(
                    id=item["id"],
                    name=item["name"],
                    color=item["color"],
                )
            )

        return labels