# 2026-02-27: Add timestamp to SearchResult and deduplicate posts

## Goal

Add a `timestamp` field to `SearchResult` and prevent duplicate posts (same author + timestamp) from being inserted. Display timestamps in the web UI.

## Context

- `SearchResult` had only `author` and `content`
- The SQLite storage used a single FTS5 virtual table, which doesn't support unique constraints
- Re-running the app would insert duplicate posts
- Post timestamps from the atproto API (`record.created_at`) were being discarded

## What was done

### 1. Updated domain model
- Added `timestamp: str` field to `SearchResult` dataclass (ISO 8601 string)

### 2. Replaced single FTS5 table with two-table schema
- `posts` — regular table with `UNIQUE(author, timestamp)` constraint
- `posts_fts` — FTS5 virtual table with external content sync: `USING fts5(author, content, content=posts, content_rowid=id)`
- `save_all()` uses `INSERT OR IGNORE` to skip duplicates, then manually inserts into FTS index for new rows
- `search()` joins `posts_fts` with `posts` to return all fields

### 3. Updated atproto adapter
- Captures `record.created_at` and passes it as `timestamp`

### 4. Updated web template
- Added Timestamp column to the results table

### 5. Updated all tests
- All `SearchResult` constructors across test files updated with `timestamp` field
- New test: `test_save_all_ignores_duplicate_author_timestamp`

## Bug fix: author search broken

After the initial implementation, searching by author (e.g. "@asmartbear") returned only one result instead of many.

**Root cause:** The new FTS5 table initially only indexed `content`, not `author`. The old single-table FTS5 had indexed both columns (`fts5(author, content)`), but the new external content table was created with only `fts5(content, ...)`.

**Fix:** Added `author` back to the FTS5 index definition and the FTS insert statement.

**Test added:** `test_search_matches_author_field` — verifies that searching by author name returns all posts by that author.

## Commits

- `be660ce` — Fixed database schema (timestamp + dedup + author search fix)

## Files changed

### Production code
- `src/bluesky_tools/domain/models.py` — added `timestamp` field
- `src/bluesky_tools/adapters/sqlite_search_repository.py` — two-table schema, INSERT OR IGNORE, FTS join query
- `src/bluesky_tools/adapters/atproto_client.py` — capture `created_at`
- `src/bluesky_tools/templates/search.html` — added Timestamp column

### Tests
- `tests/test_sqlite_search_repository.py` — added timestamp, dedup test, author search test
- `tests/test_atproto_client.py` — added timestamp assertion
- `tests/test_search_controller.py` — added timestamp to test data
- `tests/test_search_endpoint.py` — added timestamp to FAKE_POSTS
- `tests/test_seed.py` — added timestamp to test data

### Deleted
- `data/bluesky.db` — old schema, recreated on next app run

## Verification

- 12 tests passing
- pyright clean (0 errors)
- App displays all posts with timestamps; restarting doesn't create duplicates
