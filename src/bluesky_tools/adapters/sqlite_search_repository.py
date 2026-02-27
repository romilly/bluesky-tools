import sqlite3

from bluesky_tools.domain.models import SearchResult
from bluesky_tools.ports.search_repository import SearchRepository


class SqliteSearchRepository(SearchRepository):
    def __init__(self, db_path: str) -> None:
        self._conn = sqlite3.connect(db_path, check_same_thread=False)
        self._ensure_tables()

    def _ensure_tables(self) -> None:
        self._conn.execute(
            "CREATE TABLE IF NOT EXISTS posts ("
            "id INTEGER PRIMARY KEY, "
            "author TEXT NOT NULL, "
            "content TEXT NOT NULL, "
            "timestamp TEXT NOT NULL, "
            "UNIQUE(author, timestamp))"
        )
        self._conn.execute(
            "CREATE VIRTUAL TABLE IF NOT EXISTS posts_fts "
            "USING fts5(author, content, content=posts, content_rowid=id)"
        )
        self._conn.commit()

    def search(self, query: str) -> list[SearchResult]:
        escaped = '"' + query.replace('"', '""') + '"'
        rows = self._conn.execute(
            "SELECT p.author, p.content, p.timestamp "
            "FROM posts_fts fts "
            "JOIN posts p ON p.id = fts.rowid "
            "WHERE posts_fts MATCH ?",
            (escaped,),
        ).fetchall()
        return [SearchResult(author=r[0], content=r[1], timestamp=r[2]) for r in rows]

    def save_all(self, results: list[SearchResult]) -> None:
        cursor = self._conn.cursor()
        for r in results:
            cursor.execute(
                "INSERT OR IGNORE INTO posts (author, content, timestamp) "
                "VALUES (?, ?, ?)",
                (r.author, r.content, r.timestamp),
            )
            if cursor.rowcount == 1:
                rowid = cursor.lastrowid
                cursor.execute(
                    "INSERT INTO posts_fts (rowid, author, content) VALUES (?, ?, ?)",
                    (rowid, r.author, r.content),
                )
        self._conn.commit()
