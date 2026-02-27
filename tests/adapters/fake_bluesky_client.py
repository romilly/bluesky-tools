from bluesky_tools.domain.models import SearchResult
from bluesky_tools.ports.bluesky_client import BlueskyClient


class FakeBlueskyClient(BlueskyClient):
    def __init__(self, posts: list[SearchResult]) -> None:
        self._posts = posts

    def fetch_posts(self, actor: str) -> list[SearchResult]:
        return list(self._posts)
