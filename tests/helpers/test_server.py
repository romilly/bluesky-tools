import socket
import threading
import time
from contextlib import contextmanager
from typing import Generator

import httpx
import uvicorn
from fastapi import FastAPI


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_for_server(url: str, timeout: float = 5.0) -> bool:
    start = time.time()
    while time.time() - start < timeout:
        try:
            response = httpx.get(url, timeout=0.5)
            if response.status_code == 200:
                return True
        except httpx.RequestError:
            pass
        time.sleep(0.1)
    return False


@contextmanager
def run_test_server(app: FastAPI) -> Generator[str, None, None]:
    port = find_free_port()
    config = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="error")
    server = uvicorn.Server(config)

    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()

    url = f"http://127.0.0.1:{port}"
    if not wait_for_server(url):
        raise RuntimeError(f"Server failed to start on {url}")

    try:
        yield url
    finally:
        server.should_exit = True
        thread.join(timeout=2)
