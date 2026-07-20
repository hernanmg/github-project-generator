from gpg.domain.custom_field import CustomField
from gpg.infrastructure.yaml.models import ParsedYaml


class FieldsParser:
    """Parses fields.yaml into CustomField objects."""

    def parse(self, yaml: ParsedYaml) -> list[CustomField]:
        fields: list[CustomField] = []

        for item in yaml.data.get("fields", []):
            fields.append(
                CustomField(
                    id=item["id"],
                    name=item["name"],
                    field_type=item["type"],
                )
            )

        return fields