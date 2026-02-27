import sqlite3

from bluesky_tools.domain.models import SearchResult
from bluesky_tools.ports.search_repository import SearchRepository


class SqliteSearchRepository(SearchRepository):
    def __init__(self, db_path: str) -> None:
        self._conn = sqlite3.connect(db_path, check_same_thread=False)
        self._ensure_table()

    def _ensure_table(self) -> None:
        self._conn.execute(
            "CREATE VIRTUAL TABLE IF NOT EXISTS posts "
            "USING fts5(author, content)"
        )
        self._conn.commit()

    def search(self, query: str) -> list[SearchResult]:
        escaped = '"' + query.replace('"', '""') + '"'
        rows = self._conn.execute(
            "SELECT author, content FROM posts WHERE posts MATCH ?",
            (escaped,),
        ).fetchall()
        return [SearchResult(author=row[0], content=row[1]) for row in rows]

    def save_all(self, results: list[SearchResult]) -> None:
        self._conn.executemany(
            "INSERT INTO posts (author, content) VALUES (?, ?)",
            [(r.author, r.content) for r in results],
        )
        self._conn.commit()
