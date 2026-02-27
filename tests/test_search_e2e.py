import os
import tempfile
from typing import Generator

import pytest
from atproto import Client
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

from bluesky_tools.adapters.atproto_client import AtprotoBlueskyClient
from bluesky_tools.adapters.sqlite_search_repository import SqliteSearchRepository
from bluesky_tools.adapters.web_app import create_app
from bluesky_tools.domain.controller import SearchController
from bluesky_tools.seed import seed_data
from tests.helpers.test_server import run_test_server


@pytest.fixture
def server() -> Generator[str, None, None]:
    load_dotenv()
    username = os.environ["BLUESKY_USERNAME"]
    password = os.environ["BLUESKY_PASSWORD"]

    at_client = Client()
    at_client.login(username, password)
    bluesky_client = AtprotoBlueskyClient(at_client)

    with tempfile.TemporaryDirectory() as tmp:
        repository = SqliteSearchRepository(f"{tmp}/test.db")
        seed_data(bluesky_client, repository, actor="asmartbear.com")
        controller = SearchController(repository)
        app = create_app(controller)
        with run_test_server(app) as url:
            yield url


@pytest.mark.slow
def test_user_can_search_and_see_results(page: Page, server: str) -> None:
    page.goto(server)
    expect(page.locator("h1")).to_have_text("Search Posts")

    page.get_by_placeholder("Search posts...").fill("scaling")
    page.get_by_role("button", name="Search").click()

    expect(page.locator("table")).to_be_visible()
    expect(page.locator("td").first).to_contain_text("asmartbear")
