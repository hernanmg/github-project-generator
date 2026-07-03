from pathlib import Path

import yaml

from gpg.infrastructure.yaml.exceptions import (
    InvalidYamlError,
    YamlFileNotFoundError,
)
from gpg.infrastructure.yaml.models import ParsedYaml


class YamlParser:
    """Parses YAML files."""

    def parse(self, file_path: Path) -> ParsedYaml:
        file_path = file_path.resolve()

        if not file_path.exists():
            raise YamlFileNotFoundError(
                f"YAML file '{file_path}' does not exist."
            )

        try:
            with file_path.open("r", encoding="utf-8") as file:
                data = yaml.safe_load(file) or {}
        except yaml.YAMLError as exc:
            raise InvalidYamlError(
                f"Invalid YAML file: {file_path}"
            ) from exc

        if not isinstance(data, dict):
            raise InvalidYamlError(
                f"Root element must be a mapping in '{file_path}'."
            )

        return ParsedYaml(
            source=file_path,
            data=data,
        )