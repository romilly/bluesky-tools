from dataclasses import dataclass
from unittest.mock import MagicMock

from atproto_client.models.app.bsky.feed.post import Record
from hamcrest import assert_that, has_length

from bluesky_tools.adapters.atproto_client import AtprotoBlueskyClient


@dataclass
class StubAuthor:
    handle: str


@dataclass
class StubPost:
    author: StubAuthor
    record: Record


@dataclass
class StubFeedView:
    post: StubPost


def make_record(text: str) -> Record:
    return Record(text=text, created_at="2025-01-01T00:00:00Z")


def make_stub_client(feed_views: list[StubFeedView]) -> MagicMock:
    client = MagicMock()
    response = MagicMock()
    response.feed = feed_views
    client.get_author_feed.return_value = response
    return client


def test_fetch_posts_maps_feed_to_search_results() -> None:
    stub = make_stub_client([
        StubFeedView(StubPost(StubAuthor("alice.bsky.social"), make_record("Post about scaling"))),
        StubFeedView(StubPost(StubAuthor("alice.bsky.social"), make_record("Post about testing"))),
    ])
    adapter = AtprotoBlueskyClient(stub)
    results = adapter.fetch_posts("alice.bsky.social")

    assert_that(results, has_length(2))
    assert results[0].author == "alice.bsky.social"
    assert results[0].content == "Post about scaling"
    assert results[0].timestamp == "2025-01-01T00:00:00Z"
    assert results[1].content == "Post about testing"


def test_fetch_posts_empty_feed_returns_empty() -> None:
    stub = make_stub_client([])
    adapter = AtprotoBlueskyClient(stub)
    results = adapter.fetch_posts("nobody.bsky.social")

    assert_that(results, has_length(0))
