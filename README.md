# bluesky-tools

Tools to make [Bluesky](https://bsky.app/) use more productive.

Fetches posts from selected Bluesky accounts, stores them in a local SQLite database with full-text search, and provides a web interface for searching.

## Architecture

Hexagonal (ports and adapters):

```
src/bluesky_tools/
├── domain/           # Pure business logic
│   ├── models.py     # SearchResult dataclass
│   └── controller.py # SearchController use case
├── ports/            # Abstract interfaces (ABCs)
│   ├── bluesky_client.py   # BlueskyClient port
│   └── search_repository.py # SearchRepository port
└── adapters/         # Real implementations
    ├── atproto_client.py          # Fetches posts via atproto SDK
    ├── sqlite_search_repository.py # SQLite + FTS5 storage
    └── web_app.py                  # FastAPI web interface

scripts/
└── run_web.py        # Wires everything together and starts the app

tests/
├── adapters/         # Fake implementations for testing
├── helpers/          # Test utilities (e.g. test server)
└── test_*.py         # Unit, integration, and E2E tests
```

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -e .
```

Create a `.env` file with your Bluesky credentials:

```
BLUESKY_USERNAME=your.handle
BLUESKY_PASSWORD=your-app-password
```

## Running

```bash
source venv/bin/activate
python scripts/run_web.py
```

This fetches posts from configured accounts, stores them in `data/bluesky.db`, and starts a web server where you can search posts by author or content.

## Development

```bash
pip install -e .[test]
pytest                    # run tests
pytest -k "test_name"     # run specific test
pyright src/              # type checking
```

## Key Features

- Fetches posts from Bluesky accounts via the atproto SDK
- Full-text search over post content and author names (SQLite FTS5)
- Deduplication: posts with the same author and timestamp are stored only once
- Post timestamps displayed in search results
- Web UI built with FastAPI and Jinja2 templates
