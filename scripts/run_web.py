#!/usr/bin/env python3
import socket

import uvicorn

from bluesky_tools.adapters.web_app import create_app
from bluesky_tools.domain.controller import SearchController


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main() -> None:
    port = find_free_port()
    controller = SearchController()
    app = create_app(controller)
    print(f"Starting server at http://127.0.0.1:{port}")
    uvicorn.run(app, host="127.0.0.1", port=port)


if __name__ == "__main__":
    main()
