from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string

from bluesky_tools.adapters.web_app import create_app
from bluesky_tools.domain.controller import SearchController


def make_client() -> TestClient:
    controller = SearchController()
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
