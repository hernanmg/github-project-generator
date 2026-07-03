from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Estimate:
    value: int


@dataclass(slots=True, frozen=True)
class Color:
    value: str