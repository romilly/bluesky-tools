import tempfile
from pathlib import Path

from hamcrest import assert_that, has_length, empty

from bluesky_tools.adapters.sqlite_search_repository import SqliteSearchRepository
from bluesky_tools.domain.models import SearchResult


def test_save_and_search_returns_matches() -> None:
    repo = SqliteSearchRepository(":memory:")
    repo.save_all([
        SearchResult(author="@alice", content="Great thread on scaling startups", timestamp="2025-01-01T00:00:00Z"),
        SearchResult(author="@bob", content="Thoughts on product-market fit", timestamp="2025-01-01T01:00:00Z"),
    ])
    results = repo.search("scaling")
    assert_that(results, has_length(1))
    assert results[0].author == "@alice"
    assert results[0].content == "Great thread on scaling startups"
    assert results[0].timestamp == "2025-01-01T00:00:00Z"


def test_search_no_matches_returns_empty() -> None:
    repo = SqliteSearchRepository(":memory:")
    repo.save_all([
        SearchResult(author="@alice", content="Great thread on scaling startups", timestamp="2025-01-01T00:00:00Z"),
    ])
    results = repo.search("nonexistent")
    assert_that(results, empty())


def test_data_persists_across_connections() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        db_path = str(Path(tmp) / "test.db")
        repo1 = SqliteSearchRepository(db_path)
        repo1.save_all([
            SearchResult(author="@alice", content="Persistent data test", timestamp="2025-01-01T00:00:00Z"),
        ])
        repo2 = SqliteSearchRepository(db_path)
        results = repo2.search("Persistent")
        assert_that(results, has_length(1))


def test_search_matches_author_field() -> None:
    repo = SqliteSearchRepository(":memory:")
    repo.save_all([
        SearchResult(author="@alice", content="Post about scaling", timestamp="2025-01-01T00:00:00Z"),
        SearchResult(author="@alice", content="Post about testing", timestamp="2025-01-01T01:00:00Z"),
        SearchResult(author="@bob", content="Post about coding", timestamp="2025-01-01T02:00:00Z"),
    ])
    results = repo.search("alice")
    assert_that(results, has_length(2))


def test_save_all_ignores_duplicate_author_timestamp() -> None:
    repo = SqliteSearchRepository(":memory:")
    repo.save_all([
        SearchResult(author="@alice", content="First post", timestamp="2025-01-01T00:00:00Z"),
        SearchResult(author="@alice", content="Duplicate post", timestamp="2025-01-01T00:00:00Z"),
    ])
    results = repo.search("post")
    assert_that(results, has_length(1))
    assert results[0].content == "First post"
