from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(slots=True, frozen=True)
class ParsedYaml:
    source: Path
    data: dict[str, Any]