from dataclasses import dataclass


@dataclass(frozen=True)
class SearchResult:
    author: str
    content: str
    timestamp: str
