from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string

from bluesky_tools.adapters.web_app import create_app
from bluesky_tools.domain.controller import SearchController
from bluesky_tools.domain.models import SearchResult
from bluesky_tools.seed import seed_data
from tests.adapters.fake_bluesky_client import FakeBlueskyClient
from tests.adapters.fake_search_repository import FakeSearchRepository

FAKE_POSTS = [
    SearchResult(author="@asmartbear.com", content="Great thread on scaling startups", timestamp="2025-01-01T00:00:00Z"),
    SearchResult(author="@asmartbear.com", content="Thoughts on product-market fit", timestamp="2025-01-01T01:00:00Z"),
]


def make_client() -> TestClient:
    repo = FakeSearchRepository()
    bluesky_client = FakeBlueskyClient(FAKE_POSTS)
    seed_data(bluesky_client, repo, actor="asmartbear.com")
    controller = SearchController(repo)
    app = create_app(controller)
    return TestClient(app)


def test_home_page_shows_search_form() -> None:
    client = make_client()
    response = client.get("/")
    assert response.status_code == 200
    assert_that(response.text, contains_string("Search"))


def test_search_returns_results() -> None:
    client = make_client()
    response = client.post("/search", data={"query": "scaling"})
    assert response.status_code == 200
    assert_that(response.text, contains_string("asmartbear"))
    assert_that(response.text, contains_string("scaling startups"))
