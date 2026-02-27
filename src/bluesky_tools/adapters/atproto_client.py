from atproto import Client
from atproto_client.models.app.bsky.feed.post import Record

from bluesky_tools.domain.models import SearchResult
from bluesky_tools.ports.bluesky_client import BlueskyClient


class AtprotoBlueskyClient(BlueskyClient):
    def __init__(self, client: Client) -> None:
        self._client = client

    def fetch_posts(self, actor: str) -> list[SearchResult]:
        response = self._client.get_author_feed(actor=actor)
        results: list[SearchResult] = []
        for feed_view in response.feed:
            record = feed_view.post.record
            if isinstance(record, Record):
                results.append(SearchResult(
                    author=feed_view.post.author.handle,
                    content=record.text,
                    timestamp=record.created_at,
                ))
        return results
