from hamcrest import assert_that, has_length

from bluesky_tools.domain.models import SearchResult
from bluesky_tools.seed import seed_data
from tests.adapters.fake_bluesky_client import FakeBlueskyClient
from tests.adapters.fake_search_repository import FakeSearchRepository


def test_seed_data_fetches_and_saves_posts() -> None:
    posts = [
        SearchResult(author="@alice", content="Post one", timestamp="2025-01-01T00:00:00Z"),
        SearchResult(author="@alice", content="Post two", timestamp="2025-01-01T01:00:00Z"),
    ]
    client = FakeBlueskyClient(posts)
    repo = FakeSearchRepository()

    seed_data(client, repo, actor="alice")

    results = repo.search("Post")
    assert_that(results, has_length(2))
