from gpg.domain import (
    CustomField,
    FieldOption,
)
from gpg.domain.field_option_color import FieldOptionColor
from gpg.infrastructure.yaml.models import ParsedYaml


class FieldsParser:
    """Parses fields.yaml into CustomField objects."""

    def parse(
        self,
        yaml: ParsedYaml,
    ) -> list[CustomField]:

        fields: list[CustomField] = []

        for item in yaml.data.get("fields", []):

            options = [
                FieldOption(name=option["name"],
                        color=FieldOptionColor(option["color"]),
                        description=option.get(
                            "description",
                            "",
                        ),)
                for option in item.get("options", [])
            ]

            fields.append(
                CustomField(
                    id=item["id"],
                    name=item["name"],
                    field_type=item["type"],
                    options=options,
                )
            )

        return fields