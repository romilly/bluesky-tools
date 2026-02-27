from bluesky_tools.domain.models import SearchResult
from bluesky_tools.ports.search_repository import SearchRepository

SEED_POSTS = [
    SearchResult(author="@asmartbear.com", content="Great thread on scaling startups"),
    SearchResult(author="@asmartbear.com", content="Thoughts on product-market fit"),
]


def seed_data(repository: SearchRepository) -> None:
    repository.save_all(SEED_POSTS)
