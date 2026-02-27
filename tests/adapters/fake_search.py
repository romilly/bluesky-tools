from bluesky_tools.domain.models import SearchResult
from bluesky_tools.ports.search_port import SearchPort

FAKE_RESULTS = [
    SearchResult(author="@asmartbear.com", content="Great thread on scaling startups"),
    SearchResult(author="@asmartbear.com", content="Thoughts on product-market fit"),
]


class FakeSearchAdapter(SearchPort):
    def search(self, query: str) -> list[SearchResult]:
        return list(FAKE_RESULTS)
