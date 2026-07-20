from gpg.domain.view import View
from gpg.infrastructure.yaml.models import ParsedYaml


class ViewsParser:
    """Parses views.yaml into View objects."""

    def parse(self, yaml: ParsedYaml) -> list[View]:
        views: list[View] = []

        for item in yaml.data.get("views", []):
            views.append(
                View(
                    id=item["id"],
                    name=item["name"],
                    layout=item["layout"],
                )
            )

        return views