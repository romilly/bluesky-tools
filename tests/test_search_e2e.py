from typing import Generator

import pytest
from playwright.sync_api import Page, expect

from bluesky_tools.adapters.web_app import create_app
from tests.adapters.fake_search import FakeSearchAdapter
from tests.helpers.test_server import run_test_server


@pytest.fixture
def server() -> Generator[str, None, None]:
    adapter = FakeSearchAdapter()
    app = create_app(adapter)
    with run_test_server(app) as url:
        yield url


def test_user_can_search_and_see_results(page: Page, server: str) -> None:
    page.goto(server)
    expect(page.locator("h1")).to_have_text("Search Posts")

    page.get_by_placeholder("Search posts...").fill("scaling")
    page.get_by_role("button", name="Search").click()

    expect(page.locator("table")).to_be_visible()
    expect(page.locator("td").first).to_contain_text("asmartbear")
