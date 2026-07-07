from gpg.infrastructure.yaml.models import ParsedYaml
from gpg.parser.models import ViewDto


class ViewsParser:
    """Parses views.yaml into ViewDto objects."""

    def parse(self, yaml: ParsedYaml) -> list[ViewDto]:
        views: list[ViewDto] = []

        for item in yaml.data.get("views", []):
            views.append(
                ViewDto(
                    id=item["id"],
                    name=item["name"],
                    layout=item["layout"],
                )
            )

        return views