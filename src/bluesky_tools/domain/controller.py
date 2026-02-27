from bluesky_tools.domain.models import SearchResult

FIXED_RESULTS = [
    SearchResult(author="@asmartbear.com", content="Great thread on scaling startups"),
    SearchResult(author="@asmartbear.com", content="Thoughts on product-market fit"),
]


class SearchController:
    def ask(self, question: str) -> list[SearchResult]:
        return list(FIXED_RESULTS)
