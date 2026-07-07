from pathlib import Path


class QueryLoader:
    """Loads GraphQL queries and mutations from disk."""

    def __init__(
        self,
        root: Path | None = None,
    ) -> None:

        if root is None:
            root = (
                Path(__file__).parent
                / "graphql"
            )

        self._root = root

    def load_query(
        self,
        name: str,
    ) -> str:

        return self._load(
            self._root / "queries" / name
        )

    def load_mutation(
        self,
        name: str,
    ) -> str:

        return self._load(
            self._root / "mutations" / name
        )

    @staticmethod
    def _load(
        path: Path,
    ) -> str:

        return path.read_text(
            encoding="utf-8"
        )