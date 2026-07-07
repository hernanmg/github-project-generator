from gpg.infrastructure.yaml.models import ParsedYaml
from gpg.parser.models import CustomFieldDto


class FieldsParser:
    """Parses fields.yaml into CustomFieldDto objects."""

    def parse(self, yaml: ParsedYaml) -> list[CustomFieldDto]:
        fields: list[CustomFieldDto] = []

        for item in yaml.data.get("fields", []):
            fields.append(
                CustomFieldDto(
                    id=item["id"],
                    name=item["name"],
                    field_type=item["type"],
                )
            )

        return fields