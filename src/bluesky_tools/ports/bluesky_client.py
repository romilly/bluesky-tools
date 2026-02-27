from abc import ABC, abstractmethod

from bluesky_tools.domain.models import SearchResult


class BlueskyClient(ABC):
    @abstractmethod
    def fetch_posts(self, actor: str) -> list[SearchResult]: ...
