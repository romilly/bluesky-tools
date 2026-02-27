from hamcrest import assert_that, has_length, empty

from bluesky_tools.domain.controller import SearchController
from bluesky_tools.domain.models import SearchResult
from tests.adapters.fake_search_repository import FakeSearchRepository


def test_ask_returns_matching_results() -> None:
    repo = FakeSearchRepository()
    repo.save_all([
        SearchResult(author="@alice", content="Great thread on scaling startups"),
        SearchResult(author="@bob", content="Thoughts on product-market fit"),
    ])
    controller = SearchController(repo)
    results = controller.ask("scaling")
    assert_that(results, has_length(1))
    assert results[0].author == "@alice"


def test_ask_with_no_matches_returns_empty() -> None:
    repo = FakeSearchRepository()
    repo.save_all([
        SearchResult(author="@alice", content="Great thread on scaling startups"),
    ])
    controller = SearchController(repo)
    results = controller.ask("nonexistent")
    assert_that(results, empty())
