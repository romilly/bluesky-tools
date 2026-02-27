from abc import ABC, abstractmethod

from bluesky_tools.domain.models import SearchResult


class SearchRepository(ABC):
    @abstractmethod
    def search(self, query: str) -> list[SearchResult]: ...

    @abstractmethod
    def save_all(self, results: list[SearchResult]) -> None: ...
