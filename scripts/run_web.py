#!/usr/bin/env python3
import socket
from pathlib import Path

import uvicorn

from bluesky_tools.adapters.sqlite_search_repository import SqliteSearchRepository
from bluesky_tools.adapters.web_app import create_app
from bluesky_tools.domain.controller import SearchController
from bluesky_tools.seed import seed_data


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main() -> None:
    port = find_free_port()
    db_dir = Path("data")
    db_dir.mkdir(exist_ok=True)
    repository = SqliteSearchRepository(str(db_dir / "bluesky.db"))
    seed_data(repository)
    controller = SearchController(repository)
    app = create_app(controller)
    print(f"Starting server at http://127.0.0.1:{port}")
    uvicorn.run(app, host="127.0.0.1", port=port)


if __name__ == "__main__":
    main()
