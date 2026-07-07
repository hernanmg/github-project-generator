from gpg.infrastructure.yaml.models import ParsedYaml
from gpg.parser.models import LabelDto


class LabelsParser:
    """Parses labels.yaml into LabelDto objects."""

    def parse(self, yaml: ParsedYaml) -> list[LabelDto]:
        labels: list[LabelDto] = []

        for item in yaml.data.get("labels", []):
            labels.append(
                LabelDto(
                    id=item["id"],
                    name=item["name"],
                    color=item["color"],
                )
            )

        return labels