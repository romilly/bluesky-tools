#!/usr/bin/env python3
import os
import socket
from pathlib import Path

import uvicorn
from atproto import Client
from dotenv import load_dotenv

from bluesky_tools.adapters.atproto_client import AtprotoBlueskyClient
from bluesky_tools.adapters.sqlite_search_repository import SqliteSearchRepository
from bluesky_tools.adapters.web_app import create_app
from bluesky_tools.domain.controller import SearchController
from bluesky_tools.seed import seed_data


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main() -> None:
    load_dotenv()
    username = os.environ["BLUESKY_USERNAME"]
    password = os.environ["BLUESKY_PASSWORD"]

    at_client = Client()
    at_client.login(username, password)
    bluesky_client = AtprotoBlueskyClient(at_client)

    port = find_free_port()
    db_dir = Path("data")
    db_dir.mkdir(exist_ok=True)
    repository = SqliteSearchRepository(str(db_dir / "bluesky.db"))
    seed_data(bluesky_client, repository, actor="asmartbear.com")
    controller = SearchController(repository)
    app = create_app(controller)
    print(f"Starting server at http://127.0.0.1:{port}")
    uvicorn.run(app, host="127.0.0.1", port=port)


if __name__ == "__main__":
    main()
