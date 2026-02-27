from hamcrest import assert_that, has_length, empty

from bluesky_tools.domain.controller import SearchController
from bluesky_tools.domain.models import SearchResult
from tests.adapters.fake_search_repository import FakeSearchRepository


def test_ask_returns_matching_results() -> None:
    repo = FakeSearchRepository()
    repo.save_all([
        SearchResult(author="@alice", content="Great thread on scaling startups", timestamp="2025-01-01T00:00:00Z"),
        SearchResult(author="@bob", content="Thoughts on product-market fit", timestamp="2025-01-01T01:00:00Z"),
    ])
    controller = SearchController(repo)
    results = controller.ask("scaling")
    assert_that(results, has_length(1))
    assert results[0].author == "@alice"


def test_ask_with_no_matches_returns_empty() -> None:
    repo = FakeSearchRepository()
    repo.save_all([
        SearchResult(author="@alice", content="Great thread on scaling startups", timestamp="2025-01-01T00:00:00Z"),
    ])
    controller = SearchController(repo)
    results = controller.ask("nonexistent")
    assert_that(results, empty())
