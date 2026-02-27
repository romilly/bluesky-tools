from bluesky_tools.ports.bluesky_client import BlueskyClient
from bluesky_tools.ports.search_repository import SearchRepository


def seed_data(
    client: BlueskyClient,
    repository: SearchRepository,
    actor: str,
) -> None:
    posts = client.fetch_posts(actor)
    repository.save_all(posts)
