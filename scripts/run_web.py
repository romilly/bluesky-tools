#!/usr/bin/env python3
import socket

import uvicorn

from bluesky_tools.adapters.web_app import create_app
from tests.adapters.fake_search import FakeSearchAdapter


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main() -> None:
    port = find_free_port()
    adapter = FakeSearchAdapter()
    app = create_app(adapter)
    print(f"Starting server at http://127.0.0.1:{port}")
    uvicorn.run(app, host="127.0.0.1", port=port)


if __name__ == "__main__":
    main()
