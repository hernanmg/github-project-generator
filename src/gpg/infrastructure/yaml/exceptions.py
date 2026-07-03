class YamlParserError(Exception):
    """Base exception for YAML parser errors."""


class YamlFileNotFoundError(YamlParserError):
    """Raised when a YAML file cannot be found."""


class InvalidYamlError(YamlParserError):
    """Raised when a YAML file contains invalid syntax."""
    