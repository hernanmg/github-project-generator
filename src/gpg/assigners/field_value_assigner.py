from gpg.generation import GenerationContext
from gpg.repositories import FieldValueRepository


class FieldValueAssigner:
    """Assigns values to GitHub Project fields."""

    def __init__(
        self,
        repository: FieldValueRepository,
    ) -> None:

        self._repository = repository

    def assign(
        self,
        context: GenerationContext,
    ) -> None:

        for item in context.github_items:
            self._assign_item(
                context,
                item,
            )

    def _assign_item(
        self,
        context: GenerationContext,
        item,
    ) -> None:

        #
        # Próximo ticket
        #
        pass