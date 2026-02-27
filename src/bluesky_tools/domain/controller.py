from bluesky_tools.domain.models import SearchResult
from bluesky_tools.ports.search_repository import SearchRepository


class SearchController:
    def __init__(self, repository: SearchRepository) -> None:
        self._repository = repository

    def ask(self, question: str) -> list[SearchResult]:
        return self._repository.search(question)
