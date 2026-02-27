# bluesky-tools

Tools to allow make [bluesky](https://bsky.app/) use more productive.

The project will use /hexagonal architecture and start with an /sqlite database.

I want to start by populating a database of posts from selected people I follow.
I'll start with `@asmartbear.com`

## Installation

```bash
pip install -e .
```

## Development

```bash
pip install -e .[test]
pytest
```