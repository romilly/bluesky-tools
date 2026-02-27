from bluesky_tools.domain.models import SearchResult
from bluesky_tools.ports.search_repository import SearchRepository


class FakeSearchRepository(SearchRepository):
    def __init__(self) -> None:
        self._results: list[SearchResult] = []

    def search(self, query: str) -> list[SearchResult]:
        lower_query = query.lower()
        return [r for r in self._results if lower_query in r.content.lower()]

    def save_all(self, results: list[SearchResult]) -> None:
        self._results.extend(results)
