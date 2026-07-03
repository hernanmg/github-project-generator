from pathlib import Path
from typing import Annotated

import typer

from gpg import __version__
from gpg.config import ConfigurationLoader
from gpg.validation import ConfigurationValidator

app = typer.Typer(
    name="gpg",
    help="GitHub Project Generator",
    add_completion=False,
)


@app.command()
def validate(
    project: Annotated[
        Path,
        typer.Argument(
            help="Path to the project directory.",
            exists=True,
            file_okay=False,
            dir_okay=True,
            readable=True,
            resolve_path=True,
        ),
    ],
) -> None:
    """Validate a project configuration."""

    loader = ConfigurationLoader()
    validator = ConfigurationValidator()

    configuration = loader.load(project)
    result = validator.validate(configuration)

    if result.valid:
        typer.secho("✓ Configuration is valid.", fg=typer.colors.GREEN)
        raise typer.Exit(code=0)

    typer.secho("✗ Configuration is invalid.", fg=typer.colors.RED)

    for error in result.errors:
        typer.echo(f"  - {error}")

    raise typer.Exit(code=1)


@app.command()
def version() -> None:
    """Display the application version."""

    typer.echo(f"GPG {__version__}")


def main() -> None:
    app()


if __name__ == "__main__":
    main()