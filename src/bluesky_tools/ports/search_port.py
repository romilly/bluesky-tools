from abc import ABC, abstractmethod

from bluesky_tools.domain.models import SearchResult


class SearchPort(ABC):
    @abstractmethod
    def search(self, query: str) -> list[SearchResult]:
        ...
